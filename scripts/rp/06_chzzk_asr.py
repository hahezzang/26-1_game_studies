"""Stage C step 3: download Chzzk VOD audio (lowest HLS rendition) and transcribe (D-047, cf. D-036).

Waits for a GPU with >= 8 GB free (checks every 10 min) so it never displaces other jobs.
Media is deleted after transcription. Output: data/rp/raw/transcripts/<video_no>.json

  python scripts/rp/06_chzzk_asr.py [--gpu N] [--limit K]
"""
import argparse, csv, json, os, subprocess, sys, time
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
YTDLP = str(ROOT / ".venv-ytdlp/bin/yt-dlp")
ENV = {**os.environ, "PATH": "/home3/hahely/.deno/bin:" + os.environ.get("PATH", "")}
MEDIA = ROOT / "data/rp/raw/media"
OUT = ROOT / "data/rp/raw/transcripts"
SAMPLE = ROOT / "data/rp/processed/chzzk_sample.csv"


def free_gpu(min_mb=12000):
    while True:
        q = subprocess.run(["nvidia-smi", "--query-gpu=index,memory.free", "--format=csv,noheader,nounits"],
                           capture_output=True, text=True).stdout
        best = max((int(b), int(a)) for a, b in (l.split(",") for l in q.strip().splitlines()))
        if best[0] >= min_mb:
            return best[1]
        print(f"{datetime.now():%H:%M} no free GPU (best {best[0]} MB); waiting 10 min", flush=True)
        time.sleep(600)


def download_direct(vno, parts=12):
    """Fallback for replays yt-dlp cannot parse (KeyError 'sourceURL' on newer Chzzk MPDs, seen 2026-12-06):
    read the MPD ourselves, take the progressive 144p MP4, fetch it in parallel byte ranges, keep audio only."""
    import re, requests
    from concurrent.futures import ThreadPoolExecutor
    S = requests.Session(); S.headers["User-Agent"] = "Mozilla/5.0 (X11; Linux x86_64) Chrome/131"
    c = S.get(f"https://api.chzzk.naver.com/service/v3/videos/{vno}", timeout=30).json()["content"]
    mpd = S.get(f"https://apis.naver.com/neonplayer/vodplay/v2/playback/{c['videoId']}",
                params={"key": c["inKey"], "sid": "2099", "env": "real", "lc": "en_US", "cpl": "en_US"},
                headers={"Accept": "application/dash+xml"}, timeout=30).text
    reps = re.findall(r'<Representation id="([^"]+)"[^>]*bandwidth="(\d+)".*?<BaseURL>([^<]+)</BaseURL>', mpd, re.S)
    reps = [(int(b), i, u.replace("&amp;", "&")) for i, b, u in reps if u.split("?")[0].endswith(".mp4")]
    if not reps:
        raise RuntimeError("no progressive mp4 in MPD")
    _, rid, url = min(reps)
    size = int(S.head(url, timeout=30).headers["Content-Length"])
    tmp = MEDIA / f"{vno}.direct.mp4"
    with open(tmp, "wb") as f:
        f.truncate(size)
    step = -(-size // parts)

    def get(k):
        a, b = k * step, min(size, (k + 1) * step) - 1
        for attempt in range(5):
            try:
                r = S.get(url, headers={"Range": f"bytes={a}-{b}"}, timeout=120, stream=True)
                with open(tmp, "r+b") as f:
                    f.seek(a)
                    for chunk in r.iter_content(1 << 20):
                        f.write(chunk)
                return
            except requests.RequestException:
                time.sleep(5 * (attempt + 1))
        raise RuntimeError(f"range {a}-{b} failed")
    with ThreadPoolExecutor(parts) as ex:
        list(ex.map(get, range(parts)))
    out = MEDIA / f"{vno}.m4a"
    r = subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(tmp), "-vn", "-c:a", "copy", str(out)],
                       capture_output=True, text=True)
    tmp.unlink(missing_ok=True)
    if r.returncode != 0:
        raise RuntimeError("ffmpeg: " + r.stderr[-200:])
    return out


def download(vno):
    MEDIA.mkdir(parents=True, exist_ok=True)
    have = [p for p in MEDIA.glob(f"{vno}.m4a")]
    if have:  # left over from an interrupted run
        return have[0]
    cmd = [YTDLP, "-f", "worst[protocol^=http_dash]/worst", "--no-progress", "-x", "--audio-format", "m4a",
           "--concurrent-fragments", "8", "-o", str(MEDIA / f"{vno}.%(ext)s"), f"https://chzzk.naver.com/video/{vno}"]
    r = subprocess.run(cmd, capture_output=True, text=True, env=ENV)
    if r.returncode != 0 and "sourceURL" in r.stderr:
        try:
            for p in MEDIA.glob(f"{vno}.*"):
                if p.suffix in (".part", ".ytdl"):
                    p.unlink()
            return download_direct(vno)
        except Exception as e:  # noqa: BLE001
            r.stderr += f"\ndirect fallback failed: {e}"
    if r.returncode != 0:
        msg = r.stderr.strip().splitlines()[-1:]
        print(f"{vno}: download failed: {msg}", file=sys.stderr, flush=True)
        (MEDIA / f"{vno}.failed").write_text(str(msg))  # e.g. HTTP 401 = replay restricted
        return None
    f = [p for p in MEDIA.glob(f"{vno}.*") if p.suffix in (".m4a", ".mp4", ".aac")]
    return f[0] if f else None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--gpu", type=int)
    ap.add_argument("--limit", type=int, default=0)
    ap.add_argument("--prefetch", type=int, default=0, help="only download, with N parallel workers")
    ap.add_argument("--shard", default="0/1", help="i/n: this process takes sample rows i, i+n, ... (one per GPU)")
    ap.add_argument("--no-download", action="store_true", help="transcribe files a --prefetch process provides")
    a = ap.parse_args()
    if a.prefetch:
        from concurrent.futures import ThreadPoolExecutor
        rows = [r for r in csv.DictReader(SAMPLE.open())
                if not (OUT / f"{r['video_no']}.json").exists() and not (MEDIA / f"{r['video_no']}.failed").exists()]
        with ThreadPoolExecutor(a.prefetch) as ex:
            def job(r):
                f = download(r["video_no"])
                if f:  # marker written only after yt-dlp/ffmpeg finished, so the ASR side never reads a partial file
                    (MEDIA / f"{r['video_no']}.ready").write_text(f.name)
                return f
            for r, f in zip(rows, ex.map(job, rows)):
                print(r["video_no"], "ready" if f else "FAILED", flush=True)
        return
    from faster_whisper import WhisperModel, BatchedInferencePipeline
    OUT.mkdir(parents=True, exist_ok=True)
    rows = list(csv.DictReader(SAMPLE.open()))
    si, sn = map(int, a.shard.split("/"))
    todo = [r for k, r in enumerate(rows) if k % sn == si and not (OUT / f"{r['video_no']}.json").exists()]
    if a.limit:
        todo = todo[:a.limit]
    model = None
    while todo:
        r = todo.pop(0)
        vno = r["video_no"]
        if (MEDIA / f"{vno}.failed").exists():
            continue
        if a.no_download:
            have = list(MEDIA.glob(f"{vno}.m4a")) if (MEDIA / f"{vno}.ready").exists() else []
            if not have:
                todo.append(r)  # not downloaded yet: come back later
                time.sleep(30 if len(todo) > 1 else 120)
                continue
            audio = have[0]
        else:
            audio = download(vno)
        if not audio:
            continue
        for attempt in range(6):
            try:
                if model is None:
                    gpu = a.gpu if a.gpu is not None else free_gpu()
                    model = BatchedInferencePipeline(WhisperModel("large-v3", device="cuda", device_index=gpu,
                                                                  compute_type="float16"))
                t0 = time.time()
                segs, info = model.transcribe(str(audio), language="ko", vad_filter=True, batch_size=8)
                segs = list(segs)
                break
            except RuntimeError as e:  # other jobs share the GPUs; on OOM release, wait, re-pick (D-047)
                if "out of memory" not in str(e):
                    raise
                print(f"{vno}: CUDA OOM on attempt {attempt + 1}; waiting 10 min", flush=True)
                model = None
                import gc; gc.collect()
                time.sleep(600)
        else:
            print(f"{vno}: giving up after repeated OOM", flush=True)
            continue
        segments = [{"start": round(s.start, 2), "end": round(s.end, 2), "text": s.text.strip()} for s in segs]
        (OUT / f"{vno}.json").write_text(json.dumps({
            "video_no": vno, "server": r["server"], "role_class": r["role_class"], "streamer": r["streamer"],
            "model": "faster-whisper large-v3 batched", "duration": info.duration,
            "transcribed_utc": datetime.now(timezone.utc).isoformat(timespec="seconds"),
            "segments": segments}, ensure_ascii=False))
        audio.unlink(missing_ok=True)
        (MEDIA / f"{vno}.ready").unlink(missing_ok=True)
        print(f"{vno} {r['server']} {r['role_class']}: {len(segments)} segs, {info.duration/3600:.1f} h in "
              f"{(time.time()-t0)/60:.0f} min", flush=True)


if __name__ == "__main__":
    main()
