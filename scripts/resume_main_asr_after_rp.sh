#!/usr/bin/env bash
# Re-enable the main-study ASR cron (paused by D-049) once the RP Chzzk ASR processes have exited.
# Researcher request 2026-12-07: "지금 하는 작업 끝나면 자동으로 올려둬".
set -u
PIDS="$*"
for p in $PIDS; do
  while kill -0 "$p" 2>/dev/null; do sleep 60; done
done
crontab -l > /tmp/crontab.before_resume.$(date +%Y%m%d%H%M)
crontab -l | sed 's|^# PAUSED [^:]*: \(20 \* \* \* \* /home3/hahely/26-1_game_studies/scripts/run_asr_loop.sh.*\)|\1|' | crontab -
echo "$(date -Is) RP ASR finished; main ASR cron re-enabled:"
crontab -l | grep run_asr_loop
