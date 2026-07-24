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
