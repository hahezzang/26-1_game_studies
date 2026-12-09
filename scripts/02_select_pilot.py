"""Apply inclusion rules (protocol §5) to search hits and pick the pilot set (protocol §6).

Automatic rules are a pre-screen. I1 (video is mainly about the game) is approximated by the
title; every selected video gets human_check = "" so a person confirms it (README rule 3).

Pilot: per game (rdr2, gta6) 10 Frame A + 10 Frame B; plus 4 comparison videos (game = both).
RDR2 Frame A reserves 3 slots for W1 (2018) uploads and 2 for W2 (2019 PC) uploads.
At most 2 videos per channel per cell.

Outputs: data/processed/candidates.csv, data/processed/pilot_videos.csv
"""
from __future__ import annotations

import csv
import re
from collections import defaultdict

from ytlib import PROCESSED, RAW, iso_duration_s, read_jsonl

# Order matters only for readability; each is tested independently (D-041).
GAME_RE = {
    "rdr2": re.compile(r"red\s*dead\s*(redemption)?\s*(2|ii)\b|\brdr\s*2\b|\brdr2\b|red dead online", re.I),
    "gta6": re.compile(r"\bgta\s*6\b|\bgta\s*vi\b|grand theft auto\s*6\b|grand theft auto\s*vi\b|\bgta6\b", re.I),
    "gtav": re.compile(r"\bgta\s*5\b|\bgta\s*v\b|grand theft auto\s*5\b|grand theft auto\s*v\b|\bgta5\b|\bgta\s*online\b", re.I),
}
TRAILER = re.compile(r"\btrailer\b", re.I)
MUSIC_TITLE = re.compile(r"slowed|reverb|\bcover\b|\bost\b|soundtrack|\blyrics?\b|\bsong\b", re.I)
TRAILER_OK = re.compile(r"react|breakdown|analysis|everything|explained|details", re.I)
NONLATIN = re.compile(r"[^\x00-\x7F‘-‟–—…À-ɏ]")


def load():
    videos = {v["id"]: v for v in read_jsonl(RAW / "videos.jsonl")}
    hits = defaultdict(list)
    with (PROCESSED / "search_hits.csv").open() as f:
        for h in csv.DictReader(f):
            hits[h["video_id"]].append(h)
    return videos, hits


def assess(v, hs):
    sn, cd, st, pl = v["snippet"], v["contentDetails"], v.get("statistics", {}), v.get("player", {})
    title = sn.get("title", "")
    dur = iso_duration_s(cd.get("duration"))
    w, h = pl.get("embedWidth"), pl.get("embedHeight")
    vertical = bool(w and h and int(h) > int(w))
    lang = (sn.get("defaultAudioLanguage") or sn.get("defaultLanguage") or "").lower()
    mentions = {g for g, rx in GAME_RE.items() if rx.search(title)}
    frames = {x["frame"] for x in hs}
    games = {x["game"] for x in hs}
    flags = []
    if dur is None or dur < 240:
        flags.append("E1_short")
    if vertical:
        flags.append("E1_vertical")
    if sn.get("liveBroadcastContent", "none") != "none":
        flags.append("live_or_upcoming")
    if sn.get("categoryId") == "10" or MUSIC_TITLE.search(title):
        flags.append("E1_music")
    if TRAILER.search(title) and not TRAILER_OK.search(title):
        flags.append("E1_trailer")
    if "commentCount" not in st or int(st.get("commentCount", 0)) == 0:
        flags.append("I4_no_comments")
    if lang and not lang.startswith("en"):
        flags.append("I3_lang_" + lang)
    elif not lang and len(NONLATIN.findall(title)) > 3:
        flags.append("I3_nonlatin_title")
    if not mentions:
        flags.append("I1_title_no_game")
    # Topic 6 pair is GTA V vs RDR2; GTA VI is the short ending (D-041).
    if mentions == {"gtav", "rdr2"}:
        game = "both"
    elif mentions == {"gta6", "rdr2"}:
        game = "both_vi"
    elif len(mentions) == 1:
        game = next(iter(mentions))
    elif mentions:
        game = "+".join(sorted(mentions))
    else:
        game = ""
    best = min(int(x["rank"]) for x in hs)
    return {
        "video_id": v["id"], "title": title, "channel_title": sn.get("channelTitle", ""),
        "channel_id": sn.get("channelId", ""), "published_at": sn.get("publishedAt", ""),
        "duration_s": dur, "format": "stream" if (dur or 0) > 3 * 3600 or "liveStreamingDetails" in v else "video",
        "view_count": st.get("viewCount", ""), "comment_count": st.get("commentCount", ""),
        "lang": lang, "frames": "|".join(sorted(frames)), "query_games": "|".join(sorted(games)),
        "game": game, "best_rank": best, "query_ids": "|".join(sorted({x["query_id"] for x in hs})),
        "auto_flags": "|".join(flags), "auto_ok": not flags,
    }


def window_of_upload(row):
    y = row["published_at"][:7]
    if "2018-10" <= y <= "2018-12":
        return "W1"
    if "2019-11" <= y <= "2019-12":
        return "W2"
    return ""


def main():
    videos, hits = load()
    rows = [assess(videos[vid], hs) for vid, hs in hits.items() if vid in videos]
    PROCESSED.mkdir(parents=True, exist_ok=True)
    fields = list(rows[0].keys())
    with (PROCESSED / "candidates.csv").open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        w.writerows(sorted(rows, key=lambda r: (r["game"], r["frames"], r["best_rank"])))

    ok = [r for r in rows if r["auto_ok"]]
    ok.sort(key=lambda r: (r["best_rank"], -int(r["view_count"] or 0)))
    picked, used = [], set()

    def take(pred, n, frame, game, cell):
        per_ch = defaultdict(int)
        for p in picked:
            if p["pilot_cell"].startswith(f"{frame}-{game}"):
                per_ch[p["channel_id"]] += 1
        got = 0
        for r in ok:
            if got >= n:
                break
            if r["video_id"] in used or not pred(r) or per_ch[r["channel_id"]] >= 2:
                continue
            picked.append({**r, "pilot_frame": frame, "pilot_cell": cell, "human_check": "", "human_note": ""})
            used.add(r["video_id"])
            per_ch[r["channel_id"]] += 1
            got += 1
        return got

    plan = [
        ("A", "rdr2", "A-rdr2-W1", 3, lambda r: r["game"] == "rdr2" and "A" in r["frames"] and window_of_upload(r) == "W1"),
        ("A", "rdr2", "A-rdr2-W2", 2, lambda r: r["game"] == "rdr2" and "A" in r["frames"] and window_of_upload(r) == "W2"),
        ("A", "rdr2", "A-rdr2", 10, lambda r: r["game"] == "rdr2" and "A" in r["frames"]),
        ("A", "gta6", "A-gta6", 10, lambda r: r["game"] == "gta6" and "A" in r["frames"]),
        ("A", "both", "A-both", 4, lambda r: r["game"] == "both"),
        ("B", "rdr2", "B-rdr2", 10, lambda r: r["game"] == "rdr2" and "B" in r["frames"]),
        ("B", "gta6", "B-gta6", 10, lambda r: r["game"] == "gta6" and "B" in r["frames"]),
    ]
    target = {"A-rdr2": 10}
    for frame, game, cell, n, pred in plan:
        if cell == "A-rdr2":  # fill the rest of the 10 RDR2 Frame A slots
            n = target["A-rdr2"] - sum(p["pilot_cell"].startswith("A-rdr2") for p in picked)
        got = take(pred, n, frame, game, cell)
        print(f"{cell}: {got}/{n}")

    out = PROCESSED / "pilot_videos.csv"
    with out.open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(picked[0].keys()))
        w.writeheader()
        w.writerows(picked)
    print(f"candidates: {len(rows)} (auto_ok {len(ok)}); pilot: {len(picked)} -> {out}")


if __name__ == "__main__":
    main()
