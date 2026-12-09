#!/usr/bin/env python3
"""Validate research logs and datasets against the schemas in schemas/.

Checks (protocol v0.1, sections 2-4 and 7):
  * research/codebook.json is well formed (unique ids, registered inductive codes).
  * research/search_log.csv and research/screening_log.csv follow their schemas,
    and screening decisions are consistent with the inclusion/exclusion criteria.
  * data/processed/threads.csv and data/processed/comments.csv (if present) follow
    their schemas: required metadata, GTA V environments kept distinct,
    parent-child links intact, code tokens defined in the codebook, and
    agent suggestions never standing in for approved human codes.
  * No identity columns (usernames, author ids, profile links) in any table.

Data files that do not exist yet are reported, not treated as errors: no Reddit
data has been collected at this stage.

Uses the Python standard library only.

Usage:
  python scripts/validate_data.py                     # validate the repository
  python scripts/validate_data.py --strict            # warnings also fail
  python scripts/validate_data.py --threads PATH --comments PATH ...
Exit status: 0 = no errors, 1 = errors found (or warnings with --strict).
"""

from __future__ import annotations

import argparse
import csv
import json
import re
import sys
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent

GAME_ENVIRONMENTS = {
    "Minecraft": {"Minecraft"},
    "GTA V": {"GTA V single-player", "GTA Online", "FiveM", "GTA V mixed"},
}
# Screening: only these discussion_relevance values can be included (decision P-3).
INCLUDABLE_RELEVANCE = {"direct", "substantive"}
# Protocol 2.4: provisional contemporary window, October 2023 - October 2026.
CONTEMPORARY_WINDOW = (
    datetime(2023, 10, 1, tzinfo=timezone.utc),
    datetime(2026, 11, 1, tzinfo=timezone.utc),
)
# Protocol 6: no user profiles or identifying information.
FORBIDDEN_COLUMNS = {
    "author", "author_name", "author_id", "author_fullname", "username",
    "user", "user_name", "user_id", "redditor", "profile_url", "author_flair_text",
}
INCLUSION_CRITERIA = {f"I{i}" for i in range(1, 6)}
EXCLUSION_CRITERIA = {f"E{i}" for i in range(1, 6)}
# Sampling-priority signals S1-S6 (screening_log schema v0.3, D-022).
SIGNALS = {f"S{i}" for i in range(1, 7)}
CRITERIA_BY_PREFIX = {"I": INCLUSION_CRITERIA, "E": EXCLUSION_CRITERIA, "S": SIGNALS}

ID_RE = re.compile(r"^\S+$")
DATETIME_RE = re.compile(r"^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z$")
DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
INDUCTIVE_RE = re.compile(r"^IND\.[a-z0-9_]+$")


@dataclass
class Issue:
    level: str  # "ERROR" or "WARNING"
    source: str
    line: int | None
    message: str

    def __str__(self) -> str:
        where = f"{self.source}:{self.line}" if self.line else self.source
        return f"{self.level}: {where}: {self.message}"


class Report:
    def __init__(self) -> None:
        self.issues: list[Issue] = []
        self.notes: list[str] = []

    def error(self, source, line, message):
        self.issues.append(Issue("ERROR", str(source), line, message))

    def warn(self, source, line, message):
        self.issues.append(Issue("WARNING", str(source), line, message))

    def note(self, message):
        self.notes.append(message)

    @property
    def errors(self):
        return [i for i in self.issues if i.level == "ERROR"]

    @property
    def warnings(self):
        return [i for i in self.issues if i.level == "WARNING"]


# --------------------------------------------------------------------------- io

def load_json(path: Path) -> dict:
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def read_csv(path: Path) -> tuple[list[str], list[tuple[int, dict]]]:
    """Return header and (line_number, row) pairs. Line 1 is the header."""
    with open(path, encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)
        header = list(reader.fieldnames or [])
        rows = [(i + 2, {k: (v or "").strip() for k, v in row.items() if k is not None})
                for i, row in enumerate(reader)]
    return header, rows


def parse_datetime(value: str) -> datetime | None:
    if not DATETIME_RE.match(value):
        return None
    try:
        return datetime.strptime(value, "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=timezone.utc)
    except ValueError:
        return None


def parse_date(value: str) -> datetime | None:
    if not DATE_RE.match(value):
        return None
    try:
        return datetime.strptime(value, "%Y-%m-%d").replace(tzinfo=timezone.utc)
    except ValueError:
        return None


def split_list(value: str) -> list[str]:
    return [t.strip() for t in value.split("|") if t.strip()]


# --------------------------------------------------------------------- codebook

class Codebook:
    def __init__(self, data: dict):
        self.version = data.get("codebook_version")
        self.tokens: set[str] = set()
        self.single_value_dims: dict[str, str] = {}  # value token -> dimension id
        for code in data.get("codes", []):
            self.tokens.add(code["id"])
            for sub in code.get("subcategories", []):
                self.tokens.add(sub["id"])
            for val in code.get("values", []):
                self.tokens.add(val["id"])
                if code.get("single_value"):
                    self.single_value_dims[val["id"]] = code["id"]
        for code in data.get("inductive_codes", []):
            self.tokens.add(code["id"])


def validate_codebook(path: Path, report: Report) -> Codebook | None:
    try:
        data = load_json(path)
    except (OSError, json.JSONDecodeError) as exc:
        report.error(path, None, f"cannot read codebook: {exc}")
        return None
    seen: set[str] = set()

    def register(token: str):
        if token in seen:
            report.error(path, None, f"duplicate code id {token!r}")
        seen.add(token)

    for key in ("codebook_version", "status", "codes", "inductive_codes"):
        if key not in data:
            report.error(path, None, f"missing top-level key {key!r}")
    for code in data.get("codes", []):
        cid = code.get("id", "")
        if not re.match(r"^C\d+$", cid):
            report.error(path, None, f"code id {cid!r} must look like C<number>")
        register(cid)
        if not code.get("definition"):
            report.error(path, None, f"{cid}: definition is empty")
        for sub in code.get("subcategories", []) + code.get("values", []):
            if not sub.get("id", "").startswith(cid + "."):
                report.error(path, None, f"{cid}: child id {sub.get('id')!r} must start with {cid}.")
            register(sub.get("id", ""))
        if code.get("kind") == "dimension" and not code.get("values"):
            report.error(path, None, f"{cid}: dimension without values")
    for code in data.get("inductive_codes", []):
        cid = code.get("id", "")
        if not INDUCTIVE_RE.match(cid):
            report.error(path, None, f"inductive code id {cid!r} must look like IND.<lowercase_slug>")
        if not code.get("definition"):
            report.error(path, None, f"{cid}: inductive code needs a definition")
        register(cid)
    if data.get("frozen") and data.get("status") == "preliminary":
        report.error(path, None, "codebook marked frozen but status is still 'preliminary'")
    return Codebook(data)


# ---------------------------------------------------------------- generic table

def validate_table(path: Path, schema: dict, report: Report,
                   codebook: Codebook | None = None) -> list[tuple[int, dict]] | None:
    """Schema-level checks shared by all tables. Returns rows for cross checks."""
    try:
        header, rows = read_csv(path)
    except OSError as exc:
        report.error(path, None, f"cannot read file: {exc}")
        return None
    if not header:
        report.error(path, None, "file has no header row")
        return None

    fields = {f["name"]: f for f in schema["fields"]}
    for col in header:
        if col.strip().lower() in FORBIDDEN_COLUMNS:
            report.error(path, 1, f"identity column {col!r} is not allowed (protocol 6); "
                                  "use local pseudonymous ids in data/private/ only if necessary")
        elif col not in fields:
            report.warn(path, 1, f"column {col!r} is not defined in schema {schema['name']}")
    for name, spec in fields.items():
        if spec.get("required") and name not in header:
            report.error(path, 1, f"missing required column {name!r}")
    if len(set(header)) != len(header):
        report.error(path, 1, "duplicate column names in header")

    unique_seen: dict[str, dict[str, int]] = {n: {} for n, s in fields.items() if s.get("unique")}

    for line, row in rows:
        for name, spec in fields.items():
            if name not in row:
                continue
            value = row[name]
            if value == "":
                if spec.get("required"):
                    report.error(path, line, f"{name}: required value is empty")
                continue
            check_value(path, line, name, value, spec, report, codebook)
            if name in unique_seen:
                if value in unique_seen[name]:
                    report.error(path, line, f"{name}: duplicate value {value!r} "
                                             f"(first on line {unique_seen[name][value]})")
                else:
                    unique_seen[name][value] = line
    return rows


def check_value(path, line, name, value, spec, report, codebook):
    t = spec["type"]
    if t == "id":
        if not ID_RE.match(value):
            report.error(path, line, f"{name}: id must not contain whitespace: {value!r}")
    elif t == "datetime_utc":
        if parse_datetime(value) is None:
            report.error(path, line, f"{name}: expected ISO 8601 UTC like 2025-01-31T14:05:00Z, got {value!r}")
    elif t == "date":
        if parse_date(value) is None:
            report.error(path, line, f"{name}: expected date YYYY-MM-DD, got {value!r}")
    elif t == "integer":
        try:
            number = int(value)
        except ValueError:
            report.error(path, line, f"{name}: expected integer, got {value!r}")
            return
        if "minimum" in spec and number < spec["minimum"]:
            report.error(path, line, f"{name}: must be >= {spec['minimum']}, got {number}")
    elif t == "enum":
        if value not in spec["allowed"]:
            report.error(path, line, f"{name}: {value!r} not in {spec['allowed']}")
    elif t == "enum_list":
        for token in split_list(value):
            if token not in spec["allowed"]:
                report.error(path, line, f"{name}: {token!r} not in {spec['allowed']}")
    elif t == "url":
        if not re.match(r"^https?://\S+$", value):
            report.error(path, line, f"{name}: not an http(s) URL: {value!r}")
    elif t == "criteria_list":
        allowed = CRITERIA_BY_PREFIX[spec.get("allowed_prefix", "E")]
        for token in split_list(value):
            if token not in allowed:
                report.error(path, line, f"{name}: unknown criterion {token!r} (allowed {sorted(allowed)})")
    elif t == "code_list":
        if codebook is None:
            return
        tokens = split_list(value)
        dims_used: dict[str, list[str]] = {}
        for token in tokens:
            if token not in codebook.tokens:
                report.error(path, line, f"{name}: code {token!r} is not defined in codebook "
                                         f"v{codebook.version} (register inductive codes first)")
            dim = codebook.single_value_dims.get(token)
            if dim:
                dims_used.setdefault(dim, []).append(token)
        for dim, used in dims_used.items():
            if len(used) > 1:
                report.error(path, line, f"{name}: {dim} allows one value per comment, got {used}")
        if len(tokens) != len(set(tokens)):
            report.warn(path, line, f"{name}: repeated code tokens in {value!r}")
    # "string": nothing beyond the required check.


# ----------------------------------------------------------------- cross checks

def check_search_log(path, rows, report):
    for line, row in rows:
        if row.get("query") and row.get("query") != row.get("query").strip():
            report.warn(path, line, "query has leading/trailing whitespace")


def check_screening_log(path, rows, search_platforms: dict[str, str] | None, report):
    """search_platforms maps search_id -> source_platform (None if no search log)."""
    included_at: dict[str, int] = {}
    for line, row in rows:
        decision = row.get("decision")
        inc = set(split_list(row.get("inclusion_criteria_met", "")))
        exc = set(split_list(row.get("exclusion_reasons", "")))
        sid = row.get("search_id")
        if search_platforms is not None and sid:
            if sid not in search_platforms:
                report.error(path, line, f"search_id {sid!r} not found in search_log")
            elif row.get("source_platform") and row["source_platform"] != search_platforms[sid]:
                report.error(path, line, f"source_platform {row['source_platform']!r} differs from "
                                         f"search {sid} ({search_platforms[sid]!r})")
        if decision == "include":
            missing = INCLUSION_CRITERIA - inc
            if missing:
                report.error(path, line, f"decision=include but criteria not met: {sorted(missing)}")
            if exc:
                report.error(path, line, f"decision=include but exclusion reasons given: {sorted(exc)}")
            if not row.get("theme_stratum"):
                report.error(path, line, "decision=include requires theme_stratum")
            if row.get("environment") == "unclear":
                report.error(path, line, "decision=include requires a specific environment (criterion I3)")
            if "discussion_relevance" in row and row["discussion_relevance"] not in INCLUDABLE_RELEVANCE:
                report.error(path, line, f"decision=include requires discussion_relevance in "
                                         f"{sorted(INCLUDABLE_RELEVANCE)}, got {row['discussion_relevance']!r}")
            if row.get("date_verification") and row["date_verification"] != "verified_on_page":
                report.error(path, line, "decision=include requires thread_date verified on the page, "
                                         f"got date_verification={row['date_verification']!r}")
            if row.get("reply_context") == "op_only":
                report.warn(path, line, "included with reply_context='op_only' (no contextual replies)")
            if "relevance_signals" in row and not split_list(row["relevance_signals"]):
                report.warn(path, line, "included without any relevance_signals (S1-S6)")
            if row.get("mod_sense") in ("moderation", "cheating"):
                report.warn(path, line, f"included with mod_sense={row['mod_sense']!r}; check it is "
                                        "relevant for another reason")
            tdate = parse_date(row.get("thread_date", ""))
            lo, hi = CONTEMPORARY_WINDOW
            if tdate and not (lo <= tdate < hi):
                report.warn(path, line, "included thread_date outside sampling window Oct 2023-Oct 2026 (I4)")
            tid = row.get("candidate_thread_id")
            if tid in included_at:
                report.error(path, line, f"thread {tid!r} already included on line {included_at[tid]}")
            else:
                included_at[tid] = line
        elif decision == "exclude" and not exc:
            report.error(path, line, "decision=exclude requires at least one exclusion reason")
        if "E3" in exc and not row.get("duplicate_of"):
            report.error(path, line, "E3 (duplicate) requires duplicate_of")
        dims = split_list(row.get("dimensions", ""))
        if dims and row.get("theme_stratum") and row["theme_stratum"] not in dims:
            report.error(path, line, f"theme_stratum {row['theme_stratum']!r} is not among dimensions {dims}")
        env, game = row.get("environment"), row.get("game")
        if game in GAME_ENVIRONMENTS and env and env != "unclear" and env not in GAME_ENVIRONMENTS[game]:
            report.error(path, line, f"environment {env!r} does not belong to game {game!r}")
    return set(included_at)


def check_threads(path, rows, report, search_queries: set[str] | None,
                  screened_includes: set[str] | None):
    for line, row in rows:
        game, env = row.get("game"), row.get("environment")
        if game in GAME_ENVIRONMENTS and env and env not in GAME_ENVIRONMENTS[game]:
            report.error(path, line, f"environment {env!r} does not belong to game {game!r}")
        created = parse_datetime(row.get("created_utc", ""))
        retrieved = parse_datetime(row.get("retrieved_utc", ""))
        if created and retrieved and retrieved < created:
            report.error(path, line, "retrieved_utc is earlier than created_utc")
        if created and row.get("temporal_component") == "contemporary":
            lo, hi = CONTEMPORARY_WINDOW
            if not (lo <= created < hi):
                report.warn(path, line, "contemporary thread outside provisional window Oct 2023-Oct 2026")
        if search_queries is not None and row.get("query") and row["query"] not in search_queries:
            report.error(path, line, f"query {row['query']!r} not found in search_log")
        if (screened_includes is not None and row.get("selection_status") == "included"
                and row.get("thread_id") not in screened_includes):
            report.error(path, line, f"thread {row.get('thread_id')!r} is 'included' but has no "
                                     "include decision in screening_log")


def check_comments(path, rows, report, threads: dict[str, dict] | None):
    by_id = {row["comment_id"]: (line, row) for line, row in rows if row.get("comment_id")}
    for line, row in rows:
        tid, pid = row.get("thread_id"), row.get("parent_id")
        if threads is not None and tid and tid not in threads:
            report.error(path, line, f"thread_id {tid!r} not found in threads")
        try:
            depth = int(row.get("depth", ""))
        except ValueError:
            depth = None
        if pid:
            if pid == row.get("comment_id"):
                report.error(path, line, "parent_id equals comment_id")
            elif pid == tid:
                if depth is not None and depth != 0:
                    report.error(path, line, f"top-level comment must have depth 0, got {depth}")
            elif pid in by_id:
                pline, parent = by_id[pid]
                if parent.get("thread_id") != tid:
                    report.error(path, line, f"parent {pid!r} belongs to a different thread")
                try:
                    pdepth = int(parent.get("depth", ""))
                except ValueError:
                    pdepth = None
                if depth is not None and pdepth is not None and depth != pdepth + 1:
                    report.error(path, line, f"depth {depth} != parent depth {pdepth} + 1")
            else:
                report.error(path, line, f"parent_id {pid!r} is neither the thread nor a known "
                                         "comment (document missing parents via availability)")
        coding, review = row.get("coding_status"), row.get("review_status")
        human = split_list(row.get("human_codes", ""))
        agent = split_list(row.get("agent_suggested_codes", ""))
        if review == "approved" and (coding != "human_coded" or not human):
            report.error(path, line, "review_status=approved requires coding_status=human_coded "
                                     "and non-empty human_codes (agent output is not ground truth)")
        if coding == "human_coded" and not human:
            report.error(path, line, "coding_status=human_coded but human_codes is empty")
        if coding == "agent_suggested" and not agent:
            report.error(path, line, "coding_status=agent_suggested but agent_suggested_codes is empty")
        if coding in ("not_coded", "agent_suggested") and human:
            report.warn(path, line, f"human_codes present but coding_status={coding}")
        if threads is not None and tid in threads:
            c = parse_datetime(row.get("created_utc", ""))
            t = parse_datetime(threads[tid].get("created_utc", ""))
            if c and t and c < t:
                report.warn(path, line, "comment created before its thread")


# ------------------------------------------------------------------------ main

def run(paths: dict[str, Path], report: Report) -> Report:
    schemas_dir = paths["schemas"]
    schema = {n: load_json(schemas_dir / f"{n}.schema.json")
              for n in ("search_log", "screening_log", "threads", "comments")}

    codebook = validate_codebook(paths["codebook"], report)

    def table(name, codebook_=None):
        p = paths[name]
        if not p.exists():
            report.note(f"{name}: {p} not present (nothing collected yet) - skipped")
            return None
        rows = validate_table(p, schema[name], report, codebook_)
        if rows is not None:
            report.note(f"{name}: {p} - {len(rows)} data row(s)")
        return rows

    search_rows = table("search_log")
    search_platforms = ({r["search_id"]: r.get("source_platform", "") for _, r in search_rows}
                        if search_rows is not None else None)
    search_queries = {r["query"] for _, r in search_rows} if search_rows is not None else None
    if search_rows:
        check_search_log(paths["search_log"], search_rows, report)

    screening_rows = table("screening_log")
    screened_includes = None
    if screening_rows is not None:
        screened_includes = check_screening_log(paths["screening_log"], screening_rows,
                                                search_platforms, report)

    thread_rows = table("threads")
    threads = None
    if thread_rows is not None:
        check_threads(paths["threads"], thread_rows, report, search_queries, screened_includes)
        threads = {r["thread_id"]: r for _, r in thread_rows if r.get("thread_id")}

    comment_rows = table("comments", codebook)
    if comment_rows is not None:
        check_comments(paths["comments"], comment_rows, report, threads)
    return report


def default_paths(root: Path) -> dict[str, Path]:
    return {
        "schemas": root / "schemas",
        "codebook": root / "research" / "codebook.json",
        "search_log": root / "research" / "search_log.csv",
        "screening_log": root / "research" / "screening_log.csv",
        "threads": root / "data" / "processed" / "threads.csv",
        "comments": root / "data" / "processed" / "comments.csv",
    }


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--root", type=Path, default=REPO_ROOT, help="repository root")
    for name in ("codebook", "search_log", "screening_log", "threads", "comments"):
        parser.add_argument(f"--{name.replace('_', '-')}", dest=name, type=Path,
                            help=f"override path to {name}")
    parser.add_argument("--strict", action="store_true", help="treat warnings as errors")
    args = parser.parse_args(argv)

    paths = default_paths(args.root)
    for name in ("codebook", "search_log", "screening_log", "threads", "comments"):
        if getattr(args, name):
            paths[name] = getattr(args, name)

    report = run(paths, Report())
    for note in report.notes:
        print(f"INFO: {note}")
    for issue in report.issues:
        print(issue)
    n_err, n_warn = len(report.errors), len(report.warnings)
    print(f"\n{n_err} error(s), {n_warn} warning(s)")
    if n_err or (args.strict and n_warn):
        return 1
    print("Validation passed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
