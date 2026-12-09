#!/usr/bin/env bash
# Detached runner (survives agent-session restarts): finish the RP Chzzk ASR on one GPU, then re-enable the
# main-study ASR cron paused in D-049. Usage: setsid nohup bash scripts/rp/run_asr_then_resume.sh <gpu> &
set -u
cd "$(dirname "$0")/../.."
GPU=${1:-3}
LOG=data/rp/logs/asr_$(date +%Y%m%d_%H%M).log
mkdir -p data/rp/logs
/home3/hahely/.venvs/topic3_models/bin/python -u scripts/rp/06_chzzk_asr.py --no-download --gpu "$GPU" >> "$LOG" 2>&1
echo "$(date -Is) RP ASR exited with $?" >> "$LOG"
crontab -l > /tmp/crontab.before_resume.$(date +%Y%m%d%H%M)
crontab -l | sed 's|^# PAUSED [^:]*: \(20 \* \* \* \* /home3/hahely/26-1_game_studies/scripts/run_asr_loop.sh.*\)|\1|' | crontab -
echo "$(date -Is) main ASR cron re-enabled: $(crontab -l | grep run_asr_loop)" >> "$LOG"
