# scripts/backup/github/

Hourly GitHub sync for the workspace brain-repo (`kens-agents/openclaw-workspace`, private).

## Files

| File | Purpose |
|------|---------|
| `hourly_github_backup.sh` | Commits + pushes any uncommitted workspace changes to GitHub. No-op when clean. |

## How it works

- Runs hourly via the `hourly-github-backup` cron (at :05 past every hour).
- Checks `git status --porcelain` — if clean, exits immediately (no empty commits).
- If there are changes: `git add -A && git commit && git push origin master`.
- Uses the workspace's configured git identity (noreply address — never Ken's personal account).
- Outputs a one-line JSON result for cron monitoring: `{"status":"ok","action":"noop"}` or `{"status":"ok","action":"pushed","commit":"abc123"}`.
- Exits non-zero on failure so cron can alert.

## Manual use

You can also commit manually between cron runs:

```bash
cd ~/.openclaw/workspace
git add -A && git commit -m "descriptive message" && git push origin master
```

The hourly job is a safety net, not a replacement for explicit saves.

## Repo details

- **Remote:** `kens-agents/openclaw-workspace` (private)
- **Branch:** `master`
- **No secrets** in the repo — tokens live in `pass` and `openclaw.json` (which is excluded from git via `.gitignore` and backed up separately via USB as a GPG-encrypted file).
