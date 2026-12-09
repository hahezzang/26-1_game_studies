#!/usr/bin/env bash
# Daily collection step (D-039). Run once per YouTube quota day, after midnight Pacific (17:05 KST in winter).
# Order: finish searches -> reselect -> comments until the daily budget. Safe to rerun; every step resumes.
set -uo pipefail
cd "$(dirname "$0")"
PY=/home3/hahely/.venvs/topic3_models/bin/python
LOGDIR=../data/processed/logs
mkdir -p "$LOGDIR"
LOG="$LOGDIR/daily_$(date +%Y%m%d_%H%M).log"
exec 9>../data/private/run_daily.lock
flock -n 9 || { echo "another run is active" >> "$LOG"; exit 0; }

{
  echo "== start $(date -Is)"
  ROUND=r1
  TODAY=$(date +%Y%m%d)
  [ "$TODAY" -ge 20261208 ] && ROUND=r2   # day-7 re-search for new uploads
  [ "$TODAY" -ge 20261215 ] && ROUND=r3   # day-14 re-search
  $PY -u 01b_search_main.py --round r1 --budget 9500
  [ "$ROUND" != r1 ] && $PY -u 01b_search_main.py --round "$ROUND" --budget 9500
  $PY -u 02b_select_main.py
  $PY -u 03_comments.py --videos ../data/processed/main_videos.csv --budget 9800 --replies inline
  echo "== end $(date -Is)"
} >> "$LOG" 2>&1
