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
**Status**: resolved
**Area**: config

### Resolution
- **Resolved**: 2026-07-17T12:38:00-04:00
- **Notes**: Triaged during the 2026-07-17 session. The 5 detected "possible errors" were `assistant turn failed before producing content` notices (transient, recovered automatically) plus shell-quoting noise — not real defects. The two genuine issues from that era (pass inline quoting, GitHub org-slug casing) are now captured as ERR-20260717-PASS and ERR-20260717-SLUG. No further action on this sweep entry.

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

## [ERR-20260717-PASS] shell / pass token inline assignment

**Logged**: 2026-07-17T12:38:00-04:00
**Priority**: high
**Status**: resolved
**Area**: config

### Summary
Inline `TOKEN=$(pass show <entry> | head -1)` inside a command string broke the shell with a syntax error when the secret or adjacent text contained shell-special characters (e.g. a `)` in a repo description echoed nearby). Result: `syntax error near unexpected token ')'` and the whole command failed.

### Error
```
/bin/bash: -c: line 2: syntax error near unexpected token `)'
TOKEN=$(pass show github-pat-kendawson-online 2>/dev/null | head -1)
```

### Context
- Occurred repeatedly during the Nextcloud Deck / GitHub repo-index build when chaining `pass show` with other commands in one `exec` call.
- Workaround that worked: write the token to a temp file (`pass show <entry> > /tmp/x.txt`) and read it, OR call `pass` via Python `subprocess` and use `urllib` for the API call. Both avoid the broken shell substitution.

### Suggested Fix
Do not inline `pass show ... | head -1)` into a `TOKEN=$(...)` assignment when surrounding text may contain `)`, backticks, or `$`. Prefer: (a) `pass show <entry> > /tmp/tok.txt` then read the file, or (b) a Python `subprocess.run(["pass","show",entry])` block. The openclaw-nextcloud skill itself reads `NEXTCLOUD_TOKEN` from env, not via `pass` inline.

### Metadata
- Reproducible: yes (whenever special chars present)
- Related Files: skills/openclaw-nextcloud/scripts/nextcloud.js
- Pattern-Key: shell.nonzero-exit
- Recurrence-Count: 1
- First-Seen: 2026-07-17
- Last-Seen: 2026-07-17

---

## [ERR-20260717-SLUG] github / org slug casing

**Logged**: 2026-07-17T12:38:00-04:00
**Priority**: high
**Status**: resolved
**Area**: config

### Summary
Listing repos via the GitHub API with a display-style org slug returned 0 repos, making it look like the org was empty. Root cause: GitHub org slugs are lowercase; the correct slug differed from the human-readable name.

### Error
```
GET /orgs/SOLACE-Network/repos -> []   (0 repos, looked empty)
GET /orgs/EM3K/repos         -> Not Found
Actual: /orgs/solacenetwork/repos -> 2 repos; /orgs/edumatic3k/repos -> 4 repos
```

### Context
- Hit for two orgs: EM3K (display "EM3K", slug `edumatic3k`) and SOLACE Network (display "SOLACE Network", slug `solacenetwork`).
- The 5 fine-grained PATs authenticate as `kendawson-online` and are scoped per-org; the org visibility is correct, only the slug casing was wrong.
- Fix: always verify the real slug via `GET /user/orgs` or `GET /orgs/<guess>` before assuming 0 repos.

### Suggested Fix
When an org shows 0 repos, try the lowercase slug and confirm via `GET /user/orgs` (lists orgs the token can see with correct login). Record the real slug in MEMORY.md (done: edumatic3k, solacenetwork).

### Metadata
- Reproducible: yes
- Related Files: MEMORY.md (GitHub section)
- Pattern-Key: api.missing-endpoint
- Recurrence-Count: 1
- First-Seen: 2026-07-17
- Last-Seen: 2026-07-17

---
