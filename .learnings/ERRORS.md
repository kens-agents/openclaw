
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





## [ERR-20260726-003] Assumed nonexistent nextcloud-env.sh convenience script




## [ERR-20260729-001] udisksctl unmount

**Logged**: 2026-07-29T02:45:00Z
**Priority**: low
**Status**: resolved
**Area**: infra

### Summary
`udisksctl unmount` failed when using `/dev/disk/by-label/USB STICK` path.

### Error
```
Error looking up object for device /dev/disk/by-label/USB STICK
(Command exited with code 1)
```

### Context
- Attempted: `udisksctl unmount -b "/dev/disk/by-label/USB STICK"`
- The by-label symlink did not resolve to a valid udisks object.
- Fix: use the actual block device path from `lsblk` (`/dev/sdb1` and `/dev/sdb`).

### Suggested Fix
Always identify the removable device via `lsblk` first, then use the actual block device path with `udisksctl unmount -b /dev/sdX1` followed by `udisksctl power-off -b /dev/sdX`.

### Metadata
- Reproducible: no (environment-specific)
- Related Files: n/a
- Pattern-Key: fs.device-lookup
- Recurrence-Count: 1
- First-Seen: 2026-07-28
- Last-Seen: 2026-07-28

### Resolution
- **Resolved**: 2026-07-28T22:45:00Z
- **Command**: `udisksctl unmount -b /dev/sdb1 && udisksctl power-off -b /dev/sdb`
- **Notes**: Device successfully unmounted and powered off after using lsblk-discovered path.

---

