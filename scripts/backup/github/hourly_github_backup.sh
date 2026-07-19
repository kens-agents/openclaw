#!/usr/bin/env bash
# hourly_github_backup.sh — commit + push workspace to kens-agents/openclaw-workspace
# if (and only if) there are uncommitted changes. Designed for hourly cron.
#
# - No-op when the tree is clean (no empty commits, no push).
# - Uses the workspace's configured git identity (noreply address — set 2026-07-18).
# - Prints a one-line JSON result; exits non-zero on failure so the cron can alert.
#
# Manual "commit now" (option b) still works: just run the normal
#   git add -A && git commit -m "..." && git push origin master
# The hourly job is the default safety net, not a replacement for explicit saves.

set -uo pipefail
cd /home/ken/.openclaw/workspace || { echo '{"status":"error","stage":"cd"}'; exit 1; }

ts="$(date -Iseconds)"

# Anything to commit?
if [ -z "$(git status --porcelain)" ]; then
  echo "{\"status\":\"ok\",\"action\":\"noop\",\"ts\":\"$ts\"}"
  exit 0
fi

# Stage + commit + push. Author/committer come from workspace git config (noreply).
git add -A || { echo "{\"status\":\"error\",\"stage\":\"add\",\"ts\":\"$ts\"}"; exit 1; }

msg="Hourly workspace backup $ts"
if ! git commit -m "$msg" >/dev/null 2>&1; then
  echo "{\"status\":\"error\",\"stage\":\"commit\",\"ts\":\"$ts\"}"
  exit 1
fi

if ! git push origin master >/dev/null 2>&1; then
  echo "{\"status\":\"error\",\"stage\":\"push\",\"ts\":\"$ts\"}"
  exit 1
fi

head="$(git rev-parse --short HEAD)"
echo "{\"status\":\"ok\",\"action\":\"pushed\",\"commit\":\"$head\",\"ts\":\"$ts\"}"
exit 0
