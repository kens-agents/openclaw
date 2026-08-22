---

## [LRN-20260819-001] root-cause: GPG keyring lock masquerading as email-check failures

**Logged**: 2026-08-19T11:12:00Z
**Priority**: medium
**Status**: active
**Area**: hostinger, email, cron, diagnostics

### Summary
Many "check email" failures previously attributed to model failures (gemma4:cloud), cron not running, or email server unreachable were actually caused by the GPG keyring being locked (auto-locks after 24h). The `check_gpg_unlocked()` pre-check in `check_email.py` (added Aug 16) now catches this condition early and exits with an actionable message, making the failure mode transparent.

### Details
- **Before the fix**: The `check_email.py` script would attempt to read credentials via `pass`; if the GPG keyring was locked, the Mail CLI would fail with a cryptic auth error that was often misdiagnosed as a model availability issue, cron scheduler problem, or Hostinger API outage.
- **After the fix**: The script now runs `pass show test/secret` (10s timeout) before attempting mail access. If the GPG keyring is locked, it prints `GPG keyring is locked. Email check couldn't proceed.` to stderr and exits with code 1 — a clear, actionable diagnostic.
- **Impact**: When the cron log shows exit code 1 with the GPG message, the root cause is confirmed: the keyring auto-locked. Operators know to unlock the keyring manually (Ken's responsibility) rather than troubleshooting models, cron, or network.

### Diagnosis pattern for check-email-inbox cron failures
| Symptom in cron log | Likely cause | Action |
|---|---|---|
| Exit code 1, "GPG keyring is locked" | GPG auto-lock after 24h | Unlock GPG keyring manually |
| Exit code 1, Mail CLI auth error | GPG pre-check missing or `pass` misconfigured | Verify `check_gpg_unlocked()` exists and `pass` works |
| Exit code 0, "No new emails" | Normal operation | No action |
| Exit code 0, "Failed to fetch messages" | Mail CLI venv/python issue or script missing | Check venv, script path, Python interpreter |
| Model error in isolated session logs | Primary model unavailable | Check `payload.fallbacks` in cron job config |
| Cron job not firing at all | Scheduler issue | Run `openclaw cron status` and `cron list` |

### Related
- `skills/hostinger/scripts/mail/check_email.py` — `check_gpg_unlocked()` function
- `memory/2026-08-16.md` — GPG check added
- `memory/2026-08-18.md` — First real trigger (7:37 AM cron, exit code 1)
- `memory/2026-08-19.md` — Root-cause insight logged today
## [LRN-20260822-001] best_practice

**Logged**: 2026-08-22T12:38:28Z
**Priority**: medium
**Status**: promoted
**Area**: docs

### Summary
Narrating self-corrections in chat (e.g. "I won't do X again") is ephemeral and never re-read; corrections must be written to `.learnings/` to persist across sessions.

### Details
- Ken explicitly corrected this at 08:30 EDT Aug 22: chat output is transient and not inherited by future sessions, so "I won't narrate that next time" reads only as noise — zero retention value.
- The only durable, cross-session records are entries in `.learnings/` and rules promoted to `AGENTS.md`/`TOOLS.md`/`SOUL.md`.
- Ephemerally stated process corrections are functionally identical to never having stated them.

### Suggested Action
- After any user correction or self-correction, append an entry to the matching `.learnings/` file using the self-improving-agent skill logging format.
- For broadly-applicable rules, also promote a concise version to `AGENTS.md`/`TOOLS.md`/`SOUL.md`.

### Metadata
- Source: user_feedback
- Pattern-Key: workflow.self-correction-logging
- First-Seen: 2026-08-22
- Last-Seen: 2026-08-22
- Promoted: AGENTS.md

---

## [LRN-20260822-002] diagnostic: detecting false 'files keep reappearing' via mtime + git reflog

**Logged**: 2026-08-22T11:05:00Z
**Priority**: low
**Status**: active
**Area**: git, backup, forensics

### Summary
When a file is reported to 'reappear' after deletion but was not actually regenerated, the decisive signal is mtime (not btime/ctime): any write / cp (without -p) / touch / git checkout resets mtime to now, so mtime=Aug-10 rules out any later touch. btime alone is insufficient (cp into an existing path reuses the inode), but cp without -p always updates mtime.

### Details
- IDEAS.md.bak: stat showed mtime=ctime=btime=2026-08-10 17:20:56, exactly matching an agent's `cp IDEAS.md IDEAS.md.bak` at 17:20:56 EDT that day. No later touch on this inode.
- git reflog for the path showed only 'Hourly workspace backup' commits — zero checkout/reset/pull/restore ops.
- Live test: rm + bash hourly_github_backup.sh committed the deletion and pushed (17add7c); the file became permanently gone. The hourly backup does NOT restore.
- Fix: removed the artifact (17add7c) and added *.bak/*.backup to .gitignore (59f8d52).

### Suggested Action
- For 'file keeps coming back' reports, check stat (mtime+ctime+btime) + git reflog -- <path> BEFORE assuming a regenerator exists.
- Audit .gitignore for ad-hoc copy suffixes (*.bak, *.backup, *.tmp, *.orig) in any workspace that auto-commits untracked files (git add -A silently re-commits them every cycle).

### Related
- scripts/backup/github/hourly_github_backup.sh — auto-commit cron (add/commit/push only, no restore)
- skills/idea-manager/ — root version creates *.backup (distinct suffix from *.bak)

---

## [LRN-20260822-003] best_practice: workspace memory path is ~/.openclaw/workspace/memory/

**Logged**: 2026-08-22T11:48:00Z
**Priority**: high
**Status**: active
**Area**: config, fs

### Summary
The only directory the agent should write to under `~/.openclaw/` is `workspace/`. The `~/.openclaw/memory/` directory does not exist and should not be created. All memory files (daily notes, archives) live in `~/.openclaw/workspace/memory/`.

### Details
- During implementation of `idea-manager --delete --decision` persistence, the code used `self.ideas_path.parent.parent / 'memory'` which resolved to `~/.openclaw/memory/` (wrong).
- Ken explicitly corrected: "Never write to /home/ken/.openclaw/memory. The only directory you should write to in ~/.openclaw/ is workspace/."
- The fix changes both `action_delete` and `action_archive` to use `self.ideas_path.parent / 'memory'` (resolves to `~/.openclaw/workspace/memory/`).
- The stray `~/.openclaw/memory/` directory was deleted by Ken.

### Suggested Action
- Any code that writes to `~/.openclaw/` subdirectories must use `~/.openclaw/workspace/` as the base.
- Add a workspace-root constant or path helper to prevent `parent.parent` mistakes.

### Metadata
- Source: user_correction
- Pattern-Key: config.workspace-path
- First-Seen: 2026-08-22
- Last-Seen: 2026-08-22
