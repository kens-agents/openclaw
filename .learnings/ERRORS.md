# Errors

Command failures and integration errors.

---

## [ERR-20260716-001] himalaya / email send

**Logged**: 2026-07-16T17:34:00-04:00
**Priority**: high
**Status**: resolved
**Area**: config

### Summary
Himalaya reported `cannot add IMAP message` / `stream error` after sending a reply, but the SMTP send had ALREADY succeeded — causing duplicate emails to the recipient.

### Error
```
0: cannot add IMAP message
1: stream error
2: unexpected tag in command completion result
```
(Occurred on the post-send "save to Sent folder" IMAP APPEND step, NOT the send itself.)

### Context
- Command: `himalaya --config ~/bin/himalaya/config.toml template send --account nextcloud`
- Root cause 1: `folder.aliases.sent = "Sent"` but Hostinger's folder is `INBOX.Sent` → APPEND to `Sent` failed.
- Root cause 2: `message.send.pre-hook = "process-markdown.sh"` referenced a script not on PATH (exit 127) — non-fatal but noisy.
- Impact: 4 duplicate "Re: test" replies delivered to ken@kendawson.online because each "errored" attempt had actually sent via SMTP.

### Suggested Fix
- Set `folder.aliases.sent = "INBOX.Sent"` in `~/bin/himalaya/config.toml`.
- Comment out / remove the missing `message.send.pre-hook`.
- Apply a MAX 3 send attempts per email cap (see LEARNINGS.md LRN-20260716-001) so a debug loop cannot blast duplicates.

### Metadata
- Reproducible: yes (before fix)
- Related Files: ~/bin/himalaya/config.toml
- Pattern-Key: email.smtp-sends-despite-imap-error
- Recurrence-Count: 1
- See Also: LRN-20260716-001

## [ERR-20260716-PWB] openclaw_session_sweep

**Logged**: 2026-07-16T21:49:03.984Z
**Priority**: medium
**Status**: pending
**Area**: config

### Summary
Session-end sweep detected 5 possible errors in the previous OpenClaw session.

### Error
```
[assistant turn failed before producing content]
View a run and see which steps failed:
View logs for failed steps only:
gh run view <run-id> --repo owner/repo --log-failed
- `gh run list` / `gh run view <id>` / `gh run view <id> --log-failed` — workflow runs & failed-step logs
```

### Context
- Detected by the self-improvement hook on `/new` (OpenClaw has no per-tool-call hook, so errors are swept from the session transcript at session end)
- Session key: agent:main:dashboard:ba023fd6-b942-4588-9c43-648860ef1647
- Session transcript: /home/ken/.openclaw/agents/main/sessions/6f410a32-924b-49a8-99e0-7beda71318f7.jsonl
- Excerpts are truncated and redacted; check the transcript for full context

### Suggested Fix
Triage this entry: if the error was real and non-obvious, keep it and fill in the fix; otherwise mark it resolved or delete it. Before keeping it, grep for its Pattern-Key(s) and fold recurrences into the existing entry (bump Recurrence-Count) instead of duplicating.

### Metadata
- Source: openclaw-error-sweep
- Reproducible: unknown
- Pattern-Key: runtime.failure

---
