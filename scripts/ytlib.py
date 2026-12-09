"""Shared helpers: YouTube Data API v3 client (one key only), paths, pseudonymization.

The API key is read from YOUTUBE_API_KEY, else data/private/key_source.txt (D-035, D-037).
Quota is tracked per key fingerprint, because it is a per-project pool (D-043).
"""
from __future__ import annotations

import csv
import datetime as dt
import hashlib
import hmac
import json
import os
import re
import secrets
import sys
import time
from pathlib import Path

import requests

ROOT = Path(__file__).resolve().parent.parent
RESEARCH = ROOT / "research"
RAW = ROOT / "data" / "raw"
PROCESSED = ROOT / "data" / "processed"
CODED = ROOT / "data" / "coded"
PRIVATE = ROOT / "data" / "private"
TABLES = ROOT / "outputs" / "tables"

API = "https://www.googleapis.com/youtube/v3/"
QUOTA_LEDGER = RAW / "quota_ledger.csv"
FIRST_KEY_FP = "327f276e"  # key that wrote the untagged ledger rows (D-043)


def utcnow() -> str:
    return dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


class QuotaExceeded(RuntimeError):
    pass


class CommentsDisabled(RuntimeError):
    pass


def _key_from_pointer() -> str:
    """Read ONE key from an existing key file, by line number, without copying it (D-035, D-037)."""
    p = PRIVATE / "key_source.txt"
    if not p.exists():
        return ""
    path, line = (p.read_text().splitlines() + ["", "1"])[:2]
    keys = [k.strip() for k in Path(path).read_text().splitlines() if k.strip()]
    return keys[int(line) - 1]


class YT:
    """Minimal Data API client. Retries 5xx/429 with backoff; stops on quota errors."""

    def __init__(self) -> None:
        key = os.environ.get("YOUTUBE_API_KEY", "").strip() or _key_from_pointer()
        if not key:
            sys.exit("No key: export YOUTUBE_API_KEY or write data/private/key_source.txt "
                     "(line 1: key file path, line 2: 1-based line number) (D-035).")
        self.key = key
        self.key_fp = hashlib.sha256(key.encode()).hexdigest()[:8]  # identifies the quota pool (D-043)
        self.session = requests.Session()
        self.units = 0
        RAW.mkdir(parents=True, exist_ok=True)

    def get(self, endpoint: str, params: dict, cost: int) -> dict:
        params = {**params, "key": self.key}
        for attempt in range(6):
            r = self.session.get(API + endpoint, params=params, timeout=60)
            self._ledger(endpoint, cost, r.status_code, self.key_fp)
            if r.status_code == 200:
                self.units += cost
                return r.json()
            reason = ""
            try:
                reason = r.json()["error"]["errors"][0].get("reason", "")
            except Exception:
                pass
            if reason in ("quotaExceeded", "dailyLimitExceeded", "rateLimitExceeded") and r.status_code == 403:
                raise QuotaExceeded(reason)
            if reason == "commentsDisabled":
                raise CommentsDisabled(reason)
            if r.status_code in (429, 500, 502, 503, 504):
                time.sleep(2 ** attempt + secrets.randbelow(1000) / 1000)
                continue
            raise RuntimeError(f"{endpoint} HTTP {r.status_code} {reason}: {r.text[:300]}")
        raise RuntimeError(f"{endpoint}: retries exhausted")

    @staticmethod
    def _ledger(endpoint: str, cost: int, status: int, key_fp: str) -> None:
        # A ledger written before D-043 has a 4-column header; upgrade it in place.
        if QUOTA_LEDGER.exists():
            with QUOTA_LEDGER.open() as f:
                first = f.readline().strip()
            if first and not first.endswith("key_fp"):
                rows = list(csv.reader(QUOTA_LEDGER.open()))[1:]
                with QUOTA_LEDGER.open("w", newline="") as f:
                    w = csv.writer(f)
                    w.writerow(["utc", "endpoint", "cost", "http_status", "key_fp"])
                    w.writerows([(r + [""])[:5] for r in rows if r])
        new = not QUOTA_LEDGER.exists()
        with QUOTA_LEDGER.open("a", newline="") as f:
            w = csv.writer(f)
            if new:
                w.writerow(["utc", "endpoint", "cost", "http_status", "key_fp"])
            w.writerow([utcnow(), endpoint, cost, status, key_fp])


def _pacific_day(utc_iso: str) -> str:
    from zoneinfo import ZoneInfo
    t = dt.datetime.strptime(utc_iso, "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=dt.timezone.utc)
    return t.astimezone(ZoneInfo("America/Los_Angeles")).strftime("%Y-%m-%d")


def current_key_fp() -> str:
    key = os.environ.get("YOUTUBE_API_KEY", "").strip() or _key_from_pointer()
    return hashlib.sha256(key.encode()).hexdigest()[:8] if key else ""


def units_used_today(key_fp: str | None = None) -> int:
    """Units spent in the current quota day **by one key's project** (D-043).

    Quota is per Google Cloud project and resets at midnight Pacific. Rows written before
    2026-12-02 have no key_fp; they all belong to the first key, so they are attributed to it.
    """
    if not QUOTA_LEDGER.exists():
        return 0
    fp = key_fp or current_key_fp()
    today = _pacific_day(utcnow())
    with QUOTA_LEDGER.open() as f:
        return sum(int(r["cost"]) for r in csv.DictReader(f)
                   if r["http_status"] == "200" and _pacific_day(r["utc"]) == today
                   and (r.get("key_fp") or FIRST_KEY_FP) == fp)


# ---------- pseudonymization (D-035) ----------

def _pseudonym_key() -> bytes:
    PRIVATE.mkdir(parents=True, exist_ok=True)
    p = PRIVATE / "pseudonym.key"
    if not p.exists():
        p.write_bytes(secrets.token_bytes(32))
        p.chmod(0o600)
    return p.read_bytes()


_KEY: bytes | None = None


def pseudonym(channel_id: str | None) -> str | None:
    global _KEY
    if not channel_id:
        return None
    if _KEY is None:
        _KEY = _pseudonym_key()
    return "u_" + hmac.new(_KEY, channel_id.encode(), hashlib.sha256).hexdigest()[:16]


# ---------- misc ----------

_DUR = re.compile(r"P(?:(\d+)D)?T?(?:(\d+)H)?(?:(\d+)M)?(?:(\d+)S)?")


def iso_duration_s(s: str | None) -> int | None:
    if not s:
        return None
    m = _DUR.fullmatch(s)
    if not m:
        return None
    d, h, mi, se = (int(x) if x else 0 for x in m.groups())
    return d * 86400 + h * 3600 + mi * 60 + se


def read_jsonl(path: Path):
    if not path.exists():
        return
    with path.open() as f:
        for line in f:
            if line.strip():
                yield json.loads(line)
