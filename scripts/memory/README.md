# scripts/memory/

Memory maintenance tooling — scans daily notes for durable facts worth
promoting to MEMORY.md.

## Files

| File | Purpose |
|------|---------|
| `promote_scan.py` | Scans `memory/*.md` (last 7 days) for durable-fact candidates not yet in MEMORY.md. Report-only — never edits automatically. Run by the `memory-promote-scan` cron at 10:00/15:00/21:00 America/New_York. |
| `scan-log.jsonl` | JSON Lines append-only log of each scan run (timestamp, candidate count, status). Check this for scan history instead of re-running the scan manually. |

## Usage

```bash
# Run a scan (report-only, outputs to stdout + appends to scan-log.jsonl)
python3 promote_scan.py
```

No flags — the scan covers the last 7 days of `memory/*.md` by default.
Results are printed to stdout and a summary line is appended to `scan-log.jsonl`.
