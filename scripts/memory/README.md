# scripts/memory/

Memory management tooling for OpenClaw. These scripts move learnings and
daily notes through their lifecycle: from raw daily logs → promoted rules in
`MEMORY.md`, with archives for resolved or stale entries.

## Scripts

| File | Purpose |
|------|---------|
| `promote_scan.py` | Scan `memory/*.md` (last 7 days) for durable-fact candidates not yet in `MEMORY.md`. Report-only — never edits automatically. Run by the `memory-promote-scan` cron at 10:00/15:00/21:00 America/New_York. |
| `promote_to_memory.py` | Promote pending entries from `.learnings/LEARNINGS.md` to `MEMORY.md`. Supports `--auto` to promote high-priority items without confirmation. |
| `archive_cleanups.py` | Archive resolved, stale, or promoted `.learnings/` entries older than `--days` (default 30) to `memory/archives/`. |
| `weekly_promoter.sh` | Orchestrate the full weekly memory workflow: archive old entries, scan daily notes, then prompt for promotion. |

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

# Archive entries older than 30 days (dry-run by default)
python3 scripts/memory/archive_cleanups.py --days 30
python3 scripts/memory/archive_cleanups.py --days 30 --no-dry-run

# Run the full weekly workflow
bash scripts/memory/weekly_promoter.sh
```

## See also

- `docs/memory/promotion-workflow.md` — detailed promotion workflow
- `docs/memory/memory-search.md` — memory search internals
- `MEMORY.md` — curated long-term rules
- `.learnings/LEARNINGS.md` — pending learnings queue
