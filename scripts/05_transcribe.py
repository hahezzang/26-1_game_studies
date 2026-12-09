"""Creator speech layer (D-036): download audio with yt-dlp, transcribe with faster-whisper large-v3.

Audio is deleted right after transcription (D-035). Streams over 3 h are skipped unless --include-streams.
Output: data/raw/transcripts/<video_id>.json  {video_id, model, language, language_prob, duration, segments}

Run with the topic3_models venv (has faster-whisper):
  /home3/hahely/.venvs/topic3_models/bin/python scripts/05_transcribe.py [--gpu N]
"""
from __future__ import annotations

import argparse
import csv
import json
import subprocess
import sys
import os
import time
from pathlib import Path

from ytlib import PROCESSED, RAW, utcnow

YTDLP = str(Path(__file__).resolve().parent.parent / ".venv-ytdlp" / "bin" / "yt-dlp")  # 2026.11.23, D-038
ENV = {**os.environ, "PATH": "/home3/hahely/.deno/bin:" + os.environ.get("PATH", "")}
AUDIO = RAW / "audio"
OUT = RAW / "transcripts"


def pick_gpu() -> int:
    q = subprocess.run(["nvidia-smi", "--query-gpu=index,memory.free", "--format=csv,noheader,nounits"],
                       capture_output=True, text=True, check=True).stdout
    free = [(int(b), int(a)) for a, b in (l.split(",") for l in q.strip().splitlines())]
    mem, idx = max(free)
    if mem < 6000:
        sys.exit(f"no GPU with >= 6 GB free (best: GPU {idx}, {mem} MB)")
    return idx


def download(vid: str) -> "Path | None":
    AUDIO.mkdir(parents=True, exist_ok=True)
    cmd = [YTDLP, "-f", "bestaudio", "--no-playlist", "--no-progress", "--sleep-requests", "1", "--sleep-interval", "5", "--max-sleep-interval", "15",
           "-o", str(AUDIO / f"{vid}.%(ext)s"), f"https://www.youtube.com/watch?v={vid}"]
    r = subprocess.run(cmd, capture_output=True, text=True, env=ENV)
    if r.returncode != 0:
        print(f"{vid}: download failed: {r.stderr.strip().splitlines()[-1:]}", file=sys.stderr)
        return None
    files = [p for p in AUDIO.glob(f"{vid}.*") if not p.name.endswith(".part")]
    return files[0] if files else None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--videos", default=str(PROCESSED / "pilot_videos.csv"))
    ap.add_argument("--gpu", type=int)
    ap.add_argument("--include-streams", action="store_true")
    ap.add_argument("--keep-audio", action="store_true", help="debug only; violates D-035 retention rule")
    args = ap.parse_args()

    from faster_whisper import WhisperModel

    gpu = args.gpu if args.gpu is not None else pick_gpu()
    model = WhisperModel("large-v3", device="cuda", device_index=gpu, compute_type="float16")
    OUT.mkdir(parents=True, exist_ok=True)
    with open(args.videos) as f:
        vids = list(csv.DictReader(f))
    for v in vids:
        vid = v["video_id"]
        if (OUT / f"{vid}.json").exists():
            continue
        if v.get("format") == "stream" and not args.include_streams:
            print(f"{vid}: stream, skipped")
            continue
        audio = download(vid)
        if not audio:
            continue
        t0 = time.time()
        segs, info = model.transcribe(str(audio), language="en", vad_filter=True, beam_size=5)
        segments = [{"start": round(s.start, 2), "end": round(s.end, 2), "text": s.text.strip()} for s in segs]
        (OUT / f"{vid}.json").write_text(json.dumps({
            "video_id": vid, "model": "faster-whisper large-v3", "language": info.language,
            "language_prob": round(info.language_probability, 3), "duration": info.duration,
            "transcribed_utc": utcnow(), "segments": segments}))
        if not args.keep_audio:
            audio.unlink(missing_ok=True)
        print(f"{vid}: {len(segments)} segments, {info.duration / 60:.1f} min audio in {time.time() - t0:.0f}s (GPU {gpu})")


if __name__ == "__main__":
    main()
