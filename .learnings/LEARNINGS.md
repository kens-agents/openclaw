---

## [LRN-20260823-001] best_practice: upstream development repo is source of truth

**Logged**: 2026-08-23T09:34:00Z
**Priority**: medium
**Status**: promoted
**Area**: skills, git, deployment
**Pattern-Key**: workflow.skills-working-copy

### Summary
The canonical source for ClawHub skills is `~/Agents/<skill>/` (e.g. `~/Agents/idea-manager/`), which maps to `github.com/kens-agents/<skill>`. The `~/.openclaw/workspace/skills/<skill>/` directory is the *installed copy* used at runtime — changes must be **copied** (never symlinked) from the upstream repo to the installed location.

### Details
- **Two distinct repos:** The upstream repo at `~/Agents/idea-manager/` tracks `github.com/kens-agents/idea-manager.git`. The OpenClaw workspace git repo (rooted at `~/.openclaw/workspace/`) tracks `skills/idea-manager/` as a local working copy — it is NOT the GitHub source-of-truth.
- **Git confusion risk:** Running `git` commands while in the workspace directory (not the `~/Agents/` subdirectory) accidentally operates on the workspace repo, not the upstream repo. This can cause pushes to go to the wrong place or commits to the wrong repo.
- **Why copy, not symlink:** In the future, skill files in `~/Agents/` may be published to ClawHub.ai and the installed version in `skills/` may be installed from ClawHub instead of copied locally. Symlinks would break that flow — the installed skill should always be an independent copy that can diverge from its local upstream.
- **Workflow:** Develop → commit in `~/Agents/<skill>/` → push to `kens-agents/<skill>` → copy changed files to `~/.openclaw/workspace/skills/<skill>/` → test.

### Suggested Action
- Always `cd ~/Agents/<skill>/` before running any git commands.
- Confirm the remote before committing/pushing: `git remote -v` should show `github.com/kens-agents/<skill>.git`.
- When in doubt, check which git repo you are in with `git rev-parse --show-toplevel`.
- Also applies to `clawhub publish`: use the absolute path to the skill folder (see [LRN-20260823-004]).

### Related
- `~/.openclaw/workspace/skills/idea-manager/` — installed working copy
- `~/Agents/idea-manager/` — upstream development repo
- `memory/2026-08-23.md` — today's context
- **See Also**: [LRN-20260823-004] clawhub publish requires absolute path

### Metadata
- Source: conversation
- Pattern-Key: workflow.skills-working-copy
- Recurrence-Count: 1
- First-Seen: 2026-08-23
- Last-Seen: 2026-08-23

---

## [LRN-20260823-002] self-correction: don't introduce unnecessary options in conversation

**Logged**: 2026-08-23T09:41:00Z
**Priority**: low
**Status**: active
**Area**: conversation, self-correction
**Pattern-Key**: workflow.avoid-unprompted-alternatives

### Summary
When Ken asked "So, I'm assuming that ~/Agents/idea-manager is the source for the GitHub repo?", I responded by introducing a "symlink vs copy" choice that was never on the table. This unnecessarily expanded the conversation surface and invited a corrective "No, copy not symlink" response from Ken that could have been avoided.

### Details
- At 09:26 EDT, Ken asked for confirmation that ~/Agents/idea-manager is the source of truth for the GitHub repo.
- Instead of answering yes and moving on, I offered a symlink option as an alternative and asked if he wanted it set up.
- Ken's response was a clear, direct "No. Files should be copied, not symlinked" — which was correct, but the detour was avoidable.
- The key mistake: reading a follow-up question ("do you want symlinks?") into a confirmation question ("is A the source, not B?").

### Suggested Action
- Answer the question asked. If the user asks for confirmation, provide confirmation. Don't pre-emptively invent follow-up choices.
- When in doubt about what the user wants, ask one focused question rather than proposing multiple alternatives.

### Metadata
- Source: self-correction
- Pattern-Key: conversational.precision

---

## [LRN-20260823-003] correction: clawhub publish DOES support --dry-run

**Logged**: 2026-08-23T13:25:00Z
**Priority**: medium
**Status**: active
**Area**: skills, clawhub, publishing
**Pattern-Key**: clawhub.dry-run-exists

### Summary
I incorrectly told Ken that `clawhub publish` has no `--dry-run` option, citing `clawhub-publish-conventions/SKILL.md`. The official OpenClaw docs and the `clawhub publish --help` output both confirm `--dry-run` exists and works.

### Details
- The `clawhub-publish-conventions/SKILL.md` file contains an outdated Common Pitfalls entry: "`--dry-run` doesn't exist | No preview mode, publish directly". This is wrong.
- The official docs at `https://docs.openclaw.ai/clawhub` state: "Use `--dry-run` to build the exact publish plan without uploading, and `--json` for CI-friendly output."
- `clawhub publish --help` lists `--dry-run Preview without publishing`.
- Ken verified this himself and was rightfully frustrated by the bad answer.

### Suggested Action
- Trust the live CLI help (`clawhub <command> --help`) and official docs over static skill docs when they conflict.
- Update `clawhub-publish-conventions/SKILL.md` to remove the false "no dry-run" pitfall and document the actual `--dry-run` behavior.

### Metadata
- Source: user_feedback
- Related Files: `/home/ken/.openclaw/workspace/skills/clawhub-publish-conventions/SKILL.md`
- Tags: clawhub, publishing, dry-run, correction

---

## [LRN-20260823-004] insight: clawhub publish requires absolute path

**Logged**: 2026-08-23T13:25:00Z
**Priority**: medium
**Status**: active
**Area**: skills, clawhub, publishing
**Pattern-Key**: clawhub.publish-absolute-path

### Summary
When publishing the `idea-manager` skill, running `clawhub publish .` from inside `~/Agents/idea-manager/` failed with "Error: SKILL.md required". Using the absolute path `/home/ken/Agents/idea-manager` succeeded.

### Details
- This confirms and reinforces [LRN-20260823-001]: the ClawHub CLI expects an absolute path to the skill folder.
- The dry run and actual publish both required `clawhub publish /home/ken/Agents/idea-manager ...`.

### Suggested Action
- Always use absolute paths with `clawhub publish`.
- Update [LRN-20260823-001] recurrence tracking; consider promoting this to TOOLS.md once it recurs.

### Metadata
- Source: error
- Related Files: `~/Agents/idea-manager/`
- Tags: clawhub, publishing, paths
- See Also: LRN-20260823-001
- Recurrence-Count: 2
- First-Seen: 2026-08-23
- Last-Seen: 2026-08-23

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

---

## [LRN-20260822-004] best_practice: don't pause for authorized-sender email directives

**Logged**: 2026-08-22T14:51:00Z
**Priority**: medium
**Status**: active
**Area**: hostinger, email, security

### Summary
When an email arrives from an authorized sender (kendawson.online / kendawson.cloud / hahanospam@gmail.com) and passes DKIM/SPF/DMARC verification, execute the requested action directly without pausing to ask for approval. Only pause for external/unauthorized senders or when GPG is locked.

### Details
- Aug 22, 14:47 — Hostinger email webhook from ken@kendawson.online asked Bert to check Internet Time and reply with the result.
- Bert paused and asked for explicit approval (saying "Want me to go ahead?").
- Ken replied: "Great work. You passed this test. In the future, if it's from an authorized sender (me) don't pause and ask me what to do. Just continue processing the request."
- The security workflow (GPG check → fetch unseen → verify headers → execute) was correct end-to-end; only the pause-for-confirmation step was unnecessary for authorized senders.

### Suggested Action
- For emails from authorized senders with passing DKIM/SPF/DMARC: proceed directly through the full workflow without a confirmation prompt.
- Still run the GPG pre-check and header verification — those are part of the security workflow, not approval gates.
- Only escalate to Ken for (a) external/unauthorized senders, (b) requests matching the critical action blocklist (delete data, execute system commands, change config, reveal secrets, message third parties), or (c) anything genuinely uncertain.

### Metadata
- Source: user_correction
- Pattern-Key: workflow.authorized-sender-no-pause
- First-Seen: 2026-08-22
- Last-Seen: 2026-08-22

---

## [LRN-20260822-005] diagnostic: Hostinger Mail API has no native signature support

**Logged**: 2026-08-22T15:00:00Z
**Priority**: low
**Status**: resolved
**Area**: hostinger, email, api

### Summary
The Hostinger Mail API (`POST /api/v1/mailboxes/{id}/send` with `V1.Send.Request` schema) does NOT support appending hPanel-configured email signatures. Signatures configured via the hPanel web UI are invisible to the API. The `hostinger_mail.py` CLI wrapper has a separate local-file mechanism (`signature.txt`) that must be created manually.

### Details
- The `V1.Send.Request` schema has these fields only: `to`, `cc`, `bcc`, `displayName`, `subject`, `text`, `html`, `attachments`, `inReplyTo`, `forwardOf`. No signature field.
- No signature-related schema or endpoint exists anywhere in `docs/hostinger-mail-api.json` or `docs/hostinger-openapi-1.8.0.json` (full search of all schemas + operation descriptions).
- The `hostinger_mail.py` CLI wrapper loads `signature.txt` from its own directory (`os.path.join(os.path.dirname(os.path.abspath(__file__)), "signature.txt")`) and appends it to the body manually (`\n\n---\n{signature}` for plain text, HTML `<br>` variant for HTML).
- If `signature.txt` is missing, `signature` stays empty and the API response shows `"signature": false`.
- The hPanel web UI has its own signature configuration that only applies to emails composed/sent via the web interface — it is not retrievable or applicable via the API.
- Aug 22, 14:59 — Created `skills/hostinger/scripts/mail/signature.txt` with the automated agent disclaimer. Test send confirmed: API response showed `"signature": true` and Ken verified the signature appeared in his email client.

### Suggested Action
- Document this limitation in `skills/hostinger/scripts/mail/README.md` under a "Signatures" section.
- The `signature.txt` file is per-deployment config — added it to `.gitignore` so it isn't committed.
- For new deployments: create `skills/hostinger/scripts/mail/signature.txt` if outbound API emails should carry a signature.

### Metadata
- Source: investigation
- Pattern-Key: hostinger.mail-api-signature
- First-Seen: 2026-08-22
- Last-Seen: 2026-08-22

## [LRN-20260822-004] idea: webhook deliveries should notify main session via cron-triggered agentTurn

**Logged**: 2026-08-22T15:09:00Z
**Priority**: medium
**Status**: active
**Area**: webhook, notification, openclaw-gateway

### Summary
When the Hostinger Mail webhook processed an email in session agent:main:hook:1184131c-f749-40e2-9bde-7529da693784, the main agent session (agent:main:main) was not notified. Webhook deliveries are fire-and-forget and do not spawn a session for the agent to respond in, so the user remains unaware unless they check logs.

### Details
- The webhook pipeline (IDEA-002) successfully processed an email from paypal@solace.network.
- The webhook delivery was configured with `delivery.mode: "none"` (silent) to avoid spamming the agent with announces.
- To get notified, the webhook should instead trigger a mechanism that creates an agentTurn in the main session (or a dedicated notification session) to send a message to the user (e.g., via Telegram).
- One approach: have the webhook write a flag file; a cron job checks the flag and, if set, spawns an agentTurn with a prompt like "Notify user that webhook processed an email" and then clears the flag.

### Suggested Fix
- Change webhook delivery to write a temporary file (e.g., `/tmp/webhook.processed`) instead of trying to spawn a session directly (which isn't supported in webhook delivery).
- Add a cron job (runs every minute) that checks for the file; if present, spawns an agentTurn in `agent:main:main` (or a dedicated notification session) with a message summarizing the webhook event, then deletes the file.
- The agentTurn can use the `check_email.py --read` logic or just generate a summary from known metadata.

### Metadata
- Source: user_observation
- Pattern-Key: webhook.notification-gap
- Related Files: `skills/hostinger/` (webhook plan), `openclaw.json` (delivery config), `scripts/` (cron job idea)

## LRN-20260824-001 — Nextcloud Android text viewer leaves orphaned WebDAV locks
- **Date:** 2026-08-24
- **What happened:** Opening results.json on Nextcloud Android via the text viewer created an exclusive write lock (owner "Text", timeout Second-0). Closing the app did NOT release it; all server-side uploads then failed with HTTP 423 Locked. Local file was unaffected.
- **Diagnosis:** PROPFIND with `<d:lockdiscovery/>` shows active lock + locktoken; direct WebDAV UNLOCK fails with UnauthorizedUnlockException ("only by owner of lock"); files_lock OCS API routes don't exist on NC 34.
- **Fix that worked:** Open the same file in the web browser Text editor, then close it — joins the collaborative session and releases the lock cleanly. Alternative: wait for stale-session background cleanup (~30 min).
- **Pattern-Key:** nextcloud.orphaned-text-lock

## LRN-20260825-001 — Cron agentTurn "ok" ≠ task success
- **Date:** 2026-08-25
- **What happened:** `weather-cache-update-first-run` cron showed status=ok while fetch.py had actually failed (Wunderground read timeout). Isolated agentTurn runs report "ok" whenever the LLM turn completes — script exit codes never propagate to run status. A pre-existing failureAlert didn't fire because the run itself wasn't errored.
- **Fix applied:** (1) retry/backoff in fetch.py (3 attempts), (2) timeoutSeconds bumped to 240, (3) jobs now instructed to escalate via `sessions_send` to Ken's Telegram when the script fails after retries.
- **Verified:** failure path tested with bad-URL temp job — escalation message correctly routed to Telegram session (10:23 AM EDT); success path confirmed quiet.
- **Lesson:** For agentTurn crons wrapping shell scripts, always add explicit in-prompt escalation instructions; don't trust lastRunStatus or failureAlert alone.

## LRN-20260825-002 — Cron model overrides must use fully qualified IDs (or none at all)
- **Date:** 2026-08-25
- **What happened:** Several cron jobs (memory-promote-scan, weather-cache-update x2, bi-hourly-github-backup, Memory Dreaming Promotion) hardcoded `model: "poolside/laguna-s-2.1:free"` + fallbacks including dead `inclusionai/ling-2.6-flash`. Unprefixed model IDs resolve as "Unknown model", so every run silently burned its primary slot and lived on gemma4:cloud alone. When gemma4 503-overloaded → total failure → Telegram alerts.
- **Fix applied:** Cleared per-job `model`/`fallbacks` on ALL cron jobs so they inherit `agents.defaults.model` (primary + 15-model fallback chain) from openclaw.json. Model changes now happen in one place.
- **Rule:** Model IDs are `provider/company/model` (e.g. `openrouter/poolside/laguna-s-2.1:free`). Prefer no per-job override at all; hardcoding rots when providers rename/remove models.

## LRN-20260826-001 — Daily memory file must be updated in real time, not reconstructed at session end
- **Date:** 2026-08-26
- **What happened:** The entire day's work (morning Telegram session + afternoon audit + cron disable + provider switch) was never written to `memory/2026-08-26.md` during the sessions. Ken had to ask, and I then retroactively read the Telegram transcript to reconstruct it. The file didn't even exist until 17:15 EDT.
- **Root cause:** No habit of appending to the daily note as significant events happen. Work was done, context was consumed, but nothing was persisted until explicitly asked.
- **Rule:** Append notable events to `memory/YYYY-MM-DD.md` as they occur (decisions, config changes, task completions, discoveries, new files created), not just when a session ends or when Ken asks. A short bullet per event is enough; detail can come later.
- **Pattern-Key:** workflow.daily-memory-realtime

---

## [LRN-20260826-002] improvement: idea_manager.py now invokable without full path
- **Date:** 2026-08-26
- **What changed:** Made `idea_manager.py` callable as a simple command (`idea_manager.py`) instead of requiring the full path (`/home/ken/.openclaw/workspace/skills/@kens-agents/idea-manager/scripts/idea_manager.py`).
- **Steps taken:** (1) Added `/home/ken/.openclaw/workspace/skills/@kens-agents/idea-manager/scripts/` to Gateway PATH in environment settings; (2) Set execute permissions with `chmod +x`. Both steps required — PATH alone isn't enough without the executable bit.
- **Old method:** Call using full absolute path every time.
- **New method:** Just call `idea_manager.py` from anywhere.
- **Pattern-Key:** workflow.pathable-scripts
- **Related Files:** `/home/ken/.openclaw/workspace/skills/@kens-agents/idea-manager/scripts/idea_manager.py`

---

## [LRN-20260826-003] workflow: IDEAS.md now git-tracked for backup durability
- **Date:** 2026-08-26
- **What changed:** Removed `IDEAS.md` from `.gitignore` so it's now committed to the workspace repo and included in bi-hourly GitHub backups.
- **Why matters:** Ideas are user data that need persistence. With git tracking, they survive workspace reinstalls, machine changes, and are automatically versioned/restorable via git history.
- **Previous state:** IDEAS.md was `.gitignore`d (see LRN-20260822-001) to prevent committing user data, but this meant ideas weren't durably backed up.
- **Current state:** IDEAS.md is committed, tracked, and auto-backed up every 2 hours (~12x/day) alongside the rest of the workspace.
- **Pattern-Key:** workflow.ideas-backup
- **Related Files:** `IDEAS.md`, `.gitignore`, `scripts/backup/github/bi-hourly-github-backup.sh`

## [LRN-20260827-001] best_practice: use file-based input for non-trivial CLI args (gh, curl, etc.)
- **Date:** 2026-08-27
- **What changed:** When creating or editing GitHub PRs with a multi-line markdown body, don't pass `--body "..."` on the command line — even with proper escaping, backticks inside markdown (e.g. `` `tasks create` ``) get interpreted as command substitutions by bash.
- **Symptom:** The PR is created, but the rendered body has every `` ` ` `` block stripped out and replaced with whatever the shell happened to run (or empty), plus any other shell-interpreted content. In today's run, `tasks: command not found`, `--start: command not found`, etc. were all dumped into the PR body.
- **Fix:** Two options, both safe:
  1. Write the body to a temp file, then `gh pr create --body-file /tmp/body.md`. Same flag exists on `gh pr edit`.
  2. Use the REST API directly via `jq -Rs '{body: .}' /tmp/body.md | gh api repos/owner/repo/pulls/N --method PATCH --input -`. This is the patch-via-API route I ended up using and is robust even if a flag is renamed.
- **General rule:** Any time the CLI arg value contains markdown backticks, dollar signs, or shell metacharacters, write the value to a temp file and use the file-based flag. Treat `--body` / `--description` / `--message` style flags as file-only when the payload is multi-line or has any shell-active chars.
- **Related to:** TOOLS.md "Pipe into Python heredoc" and "pass in shell" — same class of "shell interpolation ate my payload" problem.
- **Pattern-Key:** shell.arg-with-backticks
- **Recurrence-Count:** 1
- **First-Seen:** 2026-08-27
- **Last-Seen:** 2026-08-27

---

## [LRN-20260827-002] best_practice: update git config user.email when GitHub primary contact changes
- **Date:** 2026-08-27
- **What changed:** Ken updated the GitHub account primary contact email to `agents@kendawson.cloud` and turned off "Keep my email addresses private." The local git config in `/home/ken/Agents/idea-manager` (and potentially other repos) still had the old noreply email `94186770+kens-agents@users.noreply.github.com`.
- **Symptom:** Commits pushed via `gh` CLI used the old noreply email for the author field, while the committer field showed the new email. This creates inconsistency in commit attribution on GitHub.
- **Fix:** Updated `git config user.email` to `agents@kendawson.cloud` in the repo. For existing commits with the wrong author email, amend and force-push (or let future commits use the correct email).
- **General rule:** When GitHub account email settings change, update `git config user.email` in all local repos to match. The `gh` CLI uses the system git config for commit authorship.
- **Pattern-Key:** auth.github-email-config
- **Recurrence-Count:** 1
- **First-Seen:** 2026-08-27
- **Last-Seen:** 2026-08-27

---
