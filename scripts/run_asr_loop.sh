#!/usr/bin/env bash
# ASR layer for the main sample (D-036, D-039). Re-reads main_videos.csv every hour, since the list grows
# as searches finish. Stops by itself when nothing new was transcribed for 48 hours.
set -uo pipefail
cd "$(dirname "$0")"
PY=/home3/hahely/.venvs/topic3_models/bin/python
LOGDIR=../data/processed/logs
mkdir -p "$LOGDIR"
exec 8>../data/private/run_asr.lock
flock -n 8 || exit 0
idle=0
while [ $idle -lt 48 ]; do
  before=$(ls ../data/raw/transcripts 2>/dev/null | wc -l)
  [ -f ../data/processed/main_videos.csv ] && \
    $PY -u 05_transcribe.py --videos ../data/processed/main_videos.csv >> "$LOGDIR/asr_$(date +%Y%m%d).log" 2>&1
  after=$(ls ../data/raw/transcripts 2>/dev/null | wc -l)
  if [ "$after" -gt "$before" ]; then idle=0; else idle=$((idle+1)); fi
  sleep 3600
done
echo "asr loop finished $(date -Is)" >> "$LOGDIR/asr_$(date +%Y%m%d).log"
