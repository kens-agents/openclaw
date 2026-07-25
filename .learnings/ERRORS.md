## [ERR-20260723-001] gh repo list

**Logged**: 2026-07-23T13:33:00Z
**Priority**: medium
**Status**: pending
**Area**: shell

### Summary
Invalid flag used when listing GitHub repositories

### Error
```
unknown shorthand flag: 'R' in -R

Usage:  gh repo list [<owner>] [flags]

Flags:
      --archived            Show only archived repositories
      --fork                Show only forks
  -q, --jq expression       Filter JSON output using a jq expression
      --json fields         Output JSON with the specified fields
  -l, --language string     Filter by primary coding language
  -L, --limit int           Maximum number of repositories to list (default 30)
      --no-archived         Omit archived repositories
      --source              Show only non-forks
  -t, --template string     Format JSON output using a Go template; see "gh help formatting"
      --topic strings       Filter by topic
      --visibility string   Filter by repository visibility: {public|private|internal}

(Command exited with code 1)
```

### Context
- Command attempted: `gh repo list -R kens-agents`
- Incorrect flag: `-R`
- Correct command: `gh repo list kens-agents`
- Environment: GitHub CLI (v2.24.0), OpenClaw workspace

### Suggested Fix
Use `gh repo list <owner>` without flags or with valid flags. The correct command for listing all repos in an owner is:
```
gh repo list kens-agents
```

### Metadata
- Reproducible: yes
- Related Files: `scripts/backup/github/`, `TOOL.md`
- Pattern-Key: shell.gh-cli-invalid-flag
- Recurrence-Count: 1
- First-Seen: 2026-07-23
- Last-Seen: 2026-07-23

---

## [ERR-20260724-001] hourly-github-backup cron job path mismatch

**Logged**: 2026-07-24T17:30:00Z
**Priority**: high
**Status**: resolved
**Area**: infra

### Summary
Cron job failed because `~` resolves differently in cron environment vs interactive shell

### Error
```
⚠️ Agent couldn't generate a response. Note: some tool actions may have already been executed — please verify before retrying.
```

### Context
- Cron job payload used `~/openclaw/workspace` instead of `/home/ken/.openclaw/workspace`
- In cron's isolated session, `~` resolves to `/home/ken` → path became `/home/ken/openclaw/workspace` (doesn't exist)
- Correct path: `/home/ken/.openclaw/workspace`
- Manual script execution worked fine when run from correct directory
- Fix: Updated cron payload to use absolute paths:
  - Changed: `bash /home/ken/.openclaw/workspace/scripts/backup/github/hourly_github_backup.sh`
  - Set cwd explicitly: `/home/ken/.openclaw/workspace`

### Suggested Fix
✅ Applied: Always use absolute paths in cron job payloads, never `~` shorthand.

### Resolution
- **Resolved**: 2026-07-24T17:30:00Z
- **Notes**: Updated cron job `hourly-github-backup` (id: 727f2a39-9b1a-4a1c-86d4-62ddc490aa4c) payload to use absolute paths. Manual test confirmed script works when run from `/home/ken/.openclaw/workspace`.

### Metadata
- Reproducible: yes
- Related Files: `scripts/backup/github/hourly_github_backup.sh`, `cron` job configuration
- Pattern-Key: cron.path-resolution
- Recurrence-Count: 1
- First-Seen: 2026-07-24
- Last-Seen: 2026-07-24

---

## [ERR-20260724-002] himalaya message delete namespace failure

**Logged**: 2026-07-24T17:02:00Z
**Priority**: high
**Status**: resolved
**Area**: config

### Summary
himalaya `message delete` command failed because Hostinger IMAP requires `INBOX.` prefix for subfolders

### Error
```
Client tried to access nonexistent namespace. (Mailbox name should probably be prefixed with: INBOX.)
```

### Context
- Command attempted: `himalaya message delete <id>`
- himalaya config had: `folder.aliases.trash = "Trash"`
- Hostinger IMAP namespace: all subfolders use `INBOX.` prefix (e.g., `INBOX.Trash`, `INBOX.Sent`, `INBOX.Drafts`)
- The delete command tried to move to "Trash" but Hostinger only recognizes "INBOX.Trash"
- Workaround: manually move to INBOX.Trash first, then delete from there

### Suggested Fix
✅ Applied: Updated `~/.config/himalaya/config.toml`:
```toml
folder.aliases.trash = "INBOX.Trash"
```

### Resolution
- **Resolved**: 2026-07-24T17:02:00Z
- **Notes**: Fixed himalaya config to use Hostinger's namespace convention. Messages now delete correctly.

### Metadata
- Reproducible: yes
- Related Files: `~/.config/himalaya/config.toml`, `himalaya` skill
- Pattern-Key: imap.namespace-mismatch
- Recurrence-Count: 1
- First-Seen: 2026-07-24
- Last-Seen: 2026-07-24

---

## [ERR-20260724-003] hostinger-mail-api SDK field name mismatches

**Logged**: 2026-07-24T19:09:00Z
**Priority**: high
**Status**: resolved
**Area**: backend

### Summary
Hostinger Mail Python SDK field names differ from expected/natural names — every assumption about field naming was wrong

### Error
```
AttributeError: 'V1MeResourceData' object has no attribute 'account_id'
AttributeError: 'V1FoldersFolder' object has no attribute 'messages_count'
AttributeError: 'V1FolderMessagesMessage' object has no attribute 'from_'
TypeError: Object of type V1FolderMessagesMessageAddress is not JSON serializable
TypeError: Object of type datetime is not JSON serializable
```

### Context
- Building CLI wrapper `hostinger_mail.py` against SDK v1.15.0
- Assumed standard field names (account_id, messages_count, from_, body, html as bool, in_reply_to as string)
- Actual names: order_resource_id (not account_id), message_count (not messages_count), from is a V1FolderMessagesMessageAddress object
- V1SendRequest uses `text`/`html` (not `body`), `html` is Optional[str] (not bool), `in_reply_to` is V1SendMessageRef(uid, folder) object
- `send_email` method is on `SendApi` class, NOT `MessagesApi`
- Response objects contain pydantic models and datetime objects that aren't JSON-serializable

### Suggested Fix
✅ Applied: Use `test_api.py` to discover actual field names before building CLI. Added flexible field extraction loop with getattr + fallback alt names + to_dict()/sanitize() for JSON serialization. Fixed send to use SendApi, text/html fields, V1SendMessageRef for threading.

### Resolution
- **Resolved**: 2026-07-24T21:43:00Z
- **Notes**: Initial fix was incomplete — alt map used `"from_"` but SDK uses `"var_from"` and `"var_date"`. Fixed on second pass: updated alt map to `{"from": "var_from", "date": "var_date", ...}` and added datetime.isoformat() serialization. Also needed datetime serialization in list/search output loops.

### Metadata
- Reproducible: yes
- Related Files: `scripts/hostinger/email-api/hostinger_mail.py`, `scripts/hostinger/email-api/test_api.py`
- Pattern-Key: api.schema-mismatch
- Recurrence-Count: 7
- First-Seen: 2026-07-24
- Last-Seen: 2026-07-24

---

## [ERR-20260724-004] edit tool triple-quote docstring corruption

**Logged**: 2026-07-24T19:09:00Z
**Priority**: medium
**Status**: resolved
**Area**: config

### Summary
The `edit` tool occasionally mangles triple-quote docstrings, producing `""` instead of `"""`, causing SyntaxError

### Error
```
SyntaxError: unterminated triple-quoted string literal (detected at line 551)
```

### Context
- When using the `edit` tool to replace blocks containing Python docstrings, the tool sometimes drops one of the three quotes
- `"""Send an email message."""` became `""Send an email message."""` after an edit
- Also happened with `"""Load the send log"""` → `""Load the send log"""`
- Hard to catch visually in the edit diff; only shows up when Python tries to parse the file

### Suggested Fix
After any edit that modifies docstrings, run `python3 -c "import ast; ast.parse(open('file').read())"` to verify syntax before testing.

### Resolution
- **Resolved**: 2026-07-24T19:09:00Z
- **Notes**: Fixed all corrupted docstrings manually. Added syntax-check habit after edits.

### Metadata
- Reproducible: yes
- Related Files: `scripts/email-api/hostinger_mail.py`
- Pattern-Key: runtime.docstring-corruption
- Recurrence-Count: 2
- First-Seen: 2026-07-24
- Last-Seen: 2026-07-24

---

## [ERR-20260724-005] edit tool can't match duplicate code blocks

**Logged**: 2026-07-24T19:09:00Z
**Priority**: medium
**Status**: resolved
**Area**: config

### Summary
The `edit` tool requires unique `oldText` — can't edit when the same code pattern appears in two functions

### Error
```
Found 2 occurrences of the text in file. The text must match exactly — please provide more context to make it unique.
```

### Context
- `cmd_messages_list` and `cmd_messages_search` both had identical message-dict construction blocks
- edit tool refused to match because oldText appeared in both locations
- Required expanding oldText to include surrounding unique context (function-specific lines before/after the shared block)

### Suggested Fix
When editing shared code patterns in multiple functions, include enough surrounding context to make oldText unique. Alternatively, refactor shared logic into a helper function first, then edit the single helper.

### Resolution
- **Resolved**: 2026-07-24T19:09:00Z
- **Notes**: Refactored message dict construction into a flexible field-extraction loop, then edited each occurrence with unique surrounding context.

### Metadata
- Reproducible: yes
- Related Files: `scripts/email-api/hostinger_mail.py`
- Pattern-Key: shell.edit-duplicate-block
- Recurrence-Count: 2
- First-Seen: 2026-07-24
- Last-Seen: 2026-07-24

---

## [ERR-20260724-006] apply_patch failed with context mismatch

**Logged**: 2026-07-24T23:00:00Z
**Priority**: medium
**Status**: pending
**Area**: tools

### Summary
`apply_patch` tool failed to apply README.md updates because the context lines in the patch didn't exactly match the current file content

### Error
```
Failed to find expected lines in /home/ken/.openclaw/workspace/README.md:
```
Followed by the full patch content that failed to match.

### Context
- Attempted to update README.md with Hostinger architecture changes using `apply_patch`
- Patch used standard diff format with `@@` line number hunks
- Tool rejected the patch because context lines didn't match exactly (even minor whitespace/wording differences cause failure)
- Multiple retry attempts failed with same error
- Root cause: context lines in patch were generated from an earlier version of the file; even small drift causes rejection

### Suggested Fix
For files with scattered changes (multiple sections), use `edit` tool with multiple `oldText`/`newText` pairs instead of `apply_patch`. The `edit` tool matches on unique text blocks rather than exact line numbers, making it more resilient to file drift.

### Metadata
- Reproducible: yes
- Related Files: `README.md`
- Pattern-Key: tool.patch-context-mismatch
- Recurrence-Count: 1
- First-Seen: 2026-07-24
- Last-Seen: 2026-07-24

---
