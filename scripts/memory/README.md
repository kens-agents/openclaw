# scripts/memory/

Memory management tooling for OpenClaw. These scripts move learnings and
daily notes through their lifecycle: from raw daily logs → promoted rules in
`MEMORY.md`, with archives for resolved or stale entries.

## Scripts

| File | Purpose |
|------|---------|
| `promote_scan.py` | Scan `memory/*.md` (last 7 days) for durable-fact candidates not yet in `MEMORY.md`. Report-only — never edits automatically. Run by the `memory-promote-scan` cron at 10:00/15:00/21:00 America/New_York. |
| `promote_to_memory.py` | Promote pending entries from `.learnings/LEARNINGS.md` to `MEMORY.md`. Supports `--auto` to promote high-priority items without confirmation, `--dry-run` to preview, and `--include-promoted` to re-promote already-promoted entries. Uses file locking (`fcntl.flock` on `MEMORY.md.lock`) and re-reads `MEMORY.md` immediately before writing to avoid conflicts with OpenClaw's built-in dreaming process. |
| `archive_cleanups.py` | Archive resolved, stale, or promoted `.learnings/` entries older than `--days` (default 90) to `memory/archives/`. |
| `weekly_promoter.sh` | Orchestrate the full weekly memory workflow: archive old entries, scan daily notes, then promote. |

## Concurrency with Dreaming

OpenClaw's built-in **dreaming** feature (`memory-core` plugin) also promotes
daily notes to `MEMORY.md` via a background sweep (light → REM → deep phases).
To prevent conflicts between the two systems:

- **`promote_to_memory.py` re-reads `MEMORY.md` right before writing** so it
  doesn't overwrite changes made by dreaming since the initial read.
- **File locking** (`fcntl.flock` on `MEMORY.md.lock`) ensures only one
  process writes at a time.

See `promote_to_memory.py` for the implementation.

## Logs

All scripts write append-only JSONL logs under this directory:

| Log | Writer |
|-----|--------|
| `logs/scan-log.jsonl` | `promote_scan.py` |
| `logs/promote_to_memory.jsonl` | `promote_to_memory.py` |
| `logs/archive_cleanups.jsonl` | `archive_cleanups.py` |
| `logs/weekly_promoter.jsonl` | `weekly_promoter.sh` |

## Quick Start

```bash
# Scan recent daily notes for promotion candidates (report only)
python3 scripts/memory/promote_scan.py

# Promote high-priority learnings automatically
python3 scripts/memory/promote_to_memory.py --auto

# Preview promotions without writing
python3 scripts/memory/promote_to_memory.py --dry-run

# Archive entries older than 90 days (dry-run by default)
python3 scripts/memory/archive_cleanups.py --days 90
python3 scripts/memory/archive_cleanups.py --days 90 --dry-run

# Run the full weekly workflow
bash scripts/memory/weekly_promoter.sh
```

## Manual Dreaming Commands

```bash
# Check dreaming status and recall store
openclaw memory status --deep

# Preview promotion candidates (no write)
openclaw memory promote

# Apply promotions to MEMORY.md
openclaw memory promote --apply

# Rebuild the memory search index
openclaw memory index --force

# Search memory from the CLI
openclaw memory search "query"
```

## See also

- `README.md` (workspace root) — full operations manual
- `docs/memory/promotion-workflow.md` — detailed promotion workflow
- `docs/memory/memory-search.md` — memory search internals
- `MEMORY.md` — curated long-term rules
- `.learnings/LEARNINGS.md` — pending learnings queue
