#!/usr/bin/env bash
# Stall guard for one workflow run (fast mode, 2026-10-19).
# Prints exactly one line and exits:
#   DONE  - the workflow's task output file has its result
#   STALL - no agent in the run has written anything for MINUTES minutes
# Usage: bash watchdog.sh "<run transcript dir>" "<task output file>" [MINUTES, default 20]
# Start it with Bash run_in_background right after launching a stage.
# On STALL the conductor stops the run (TaskStop) and re-runs it with resumeFromRunId,
# so finished agents replay from cache and only the stuck one starts again.

RUN_DIR="$1"
OUT="$2"
MIN="${3:-20}"
LIMIT=$((MIN * 60))

while true; do
  if [ -n "$OUT" ] && [ -s "$OUT" ] && grep -q '"stage"' "$OUT" 2>/dev/null; then
    echo "DONE: the workflow wrote its result"
    exit 0
  fi
  newest=$(ls -t "$RUN_DIR"/agent-*.jsonl "$RUN_DIR"/journal.jsonl 2>/dev/null | head -1)
  if [ -n "$newest" ]; then
    age=$(( $(date +%s) - $(stat -c %Y "$newest") ))
    if [ "$age" -gt "$LIMIT" ]; then
      echo "STALL: no agent activity for $((age / 60)) min (last file: $(basename "$newest"))"
      exit 0
    fi
  fi
  sleep 60
done
