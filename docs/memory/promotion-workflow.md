# Memory Promotion Workflow

Workspace memory is managed through a set of scripts in `scripts/memory/`.

## Scripts

| Script | Purpose |
|--------|---------|
| `promote_scan.py` | Scan `memory/*.md` daily logs for durable facts worth promoting |
| `promote_to_memory.py` | Promote pending `.learnings/LEARNINGS.md` entries to `MEMORY.md` |
| `archive_cleanups.py` | Move resolved/old `.learnings/` entries to `memory/archives/` |
| `weekly_promoter.sh` | Orchestrate the full weekly promotion workflow |

## Logs

Logs are written to `scripts/memory/logs/` as JSONL files:
- `scan-log.jsonl`
- `promote_to_memory.jsonl`
- `archive_cleanups.jsonl`
- `weekly_promoter.jsonl`

## Running Manually

```bash
cd /home/ken/.openclaw/workspace
python3 scripts/memory/promote_to_memory.py --auto
python3 scripts/memory/archive_cleanups.py --days 30
```

## Best Practices

- Promote broadly-applicable rules to `MEMORY.md`
- Keep `MEMORY.md` compact — link to `docs/` for detail
- Archive resolved/old entries to keep `.learnings/` manageable
- See `docs/memory/promotion-targets.md` for the full promotion target matrix (which file gets which kind of learning)
