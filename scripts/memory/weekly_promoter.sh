#!/usr/bin/env bash
# weekly_promoter.sh — Weekly memory management orchestration.
# Runs promote_scan.py, promote_to_memory.py (auto mode), and archive_cleanups.py.
# Intended to be run manually or via cron once per week.
set -euo pipefail

WORKSPACE="/home/ken/.openclaw/workspace"
SCRIPT_DIR="${WORKSPACE}/scripts/memory"
LOG_DIR="${SCRIPT_DIR}/logs"

mkdir -p "${LOG_DIR}"

TIMESTAMP=$(date -Iseconds)
LOG_FILE="${LOG_DIR}/weekly_promoter.jsonl"

# Helper to append JSONL log entries
log() {
  local event="$1"
  local detail="${2:-{}}"
  printf '%s\n' "{\"ts\":\"${TIMESTAMP}\",\"event\":\"${event}\",${detail}}" >> "${LOG_FILE}"
}

echo "=== Weekly Memory Promotion — ${TIMESTAMP} ==="
log "weekly_start" "\"dry_run\":false,\"source\":\"weekly_promoter.sh\""

# 1. Scan daily memory logs for promotion candidates
echo "[1/3] Running promote_scan.py..."
python3 "${SCRIPT_DIR}/promote_scan.py" || true

# 2. Promote pending high/critical learnings to MEMORY.md
echo "[2/3] Running promote_to_memory.py..."
python3 "${SCRIPT_DIR}/promote_to_memory.py" --auto || true

# 3. Archive old/resolved .learnings entries
echo "[3/3] Running archive_cleanups.py..."
python3 "${SCRIPT_DIR}/archive_cleanups.py" || true

echo "=== Weekly memory promotion complete ==="
log "weekly_complete" "\"status\":\"ok\""
