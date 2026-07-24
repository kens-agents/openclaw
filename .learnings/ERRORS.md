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
