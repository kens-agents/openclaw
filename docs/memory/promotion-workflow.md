# Memory Promotion Workflow

Workspace memory is managed through a set of scripts in `scripts/memory/`.

## Scripts

| Script | Purpose |
|--------|--------|
| `promote_scan.py` | Scan `memory/*.md` (last 7 days) for durable-fact candidates not yet in `MEMORY.md`. Report-only — never edits automatically. |
| `promote_to_memory.py` | Promote pending `.learnings/LEARNINGS.md` entries to `MEMORY.md`. Uses file locking and re-reads `MEMORY.md` before writing to avoid conflicts with OpenClaw's built-in dreaming process. |
| `archive_cleanups.py` | Move resolved/old `.learnings/` entries to `memory/archives/` (default cutoff: 90 days). |
| `weekly_promoter.sh` | Orchestrate the full weekly promotion workflow. |

## Logs

Logs are written to `scripts/memory/logs/` as JSONL files:
- `scan-log.jsonl`
- `promote_to_memory.jsonl`
- `archive_cleanups.jsonl`
- `weekly_promoter.jsonl`

## Concurrency with Dreaming

OpenClaw's built-in **dreaming** feature (`memory-core` plugin) also
promotes daily notes to `MEMORY.md` via a background sweep (light →
REM → deep phases). To prevent conflicts:

- `promote_to_memory.py` re-reads `MEMORY.md` right before writing
  so it doesn't overwrite changes made by dreaming since the initial
  read.
- File locking (`fcntl.flock` on `MEMORY.md.lock`) ensures only one
  process writes at a time.

See `scripts/memory/README.md` for details.

## Running Manually

```bash
cd /home/ken/.openclaw/workspace
python3 scripts/memory/promote_to_memory.py --auto
python3 scripts/memory/archive_cleanups.py --days 90
python3 scripts/memory/archive_cleanups.py --days 90 --dry-run
```

## Best Practices

- Promote broadly-applicable rules to `MEMORY.md`
- Keep `MEMORY.md` compact — link to `docs/` for detail
- Archive resolved/old entries to keep `.learnings/` manageable
- See `docs/memory/promotion-targets.md` for the full promotion target matrix (which file gets which kind of learning)
