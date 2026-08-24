#!/usr/bin/env python3
"""
log_conditions.py — Temporary script for 2-week emoji data gathering.

Reads the cached 10-day-weather.json and logs condition data for analysis.
Only logs new dates — skips entries already in the log to avoid duplicates.

Usage:
  python3 log_conditions.py

Output:
  Appends to condition-log.jsonl (one JSON line per forecast day per run)
"""

import json
import sys
from datetime import datetime, timezone
from pathlib import Path


def load_existing_dates(log_path):
    """Load all date_us values already in the log."""
    if not log_path.exists():
        return set()

    dates = set()
    with open(log_path, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            try:
                entry = json.loads(line)
                dates.add(entry.get("date_us"))
            except json.JSONDecodeError:
                continue
    return dates


def main():
    script_dir = Path(__file__).resolve().parent
    json_path = script_dir / "10-day-weather.json"
    log_path = script_dir / "condition-log.jsonl"

    if not json_path.exists():
        print(f"ERROR: {json_path} not found. Run fetch.py first.", file=sys.stderr)
        sys.exit(1)

    with open(json_path, "r", encoding="utf-8") as f:
        data = json.load(f)

    days = data.get("days", [])
    if not days:
        print("WARNING: no days found in forecast data", file=sys.stderr)
        return

    # Load existing dates to avoid duplicates
    existing_dates = load_existing_dates(log_path)

    fetched_at = datetime.now(timezone.utc).isoformat()
    new_entries = 0

    with open(log_path, "a", encoding="utf-8") as log:
        for day in days:
            date_us = day.get("date_us")
            # Skip if this date already exists in the log
            if date_us in existing_dates:
                continue

            entry = {
                "logged_at": fetched_at,
                "emoji": day.get("emoji"),
                "date_us": date_us,
                "narrative": day.get("narrative"),
                "high_f": day.get("high_f"),
                "low_f": day.get("low_f"),
            }
            log.write(json.dumps(entry, ensure_ascii=False) + "\n")
            new_entries += 1

    if new_entries > 0:
        print(f"OK: logged {new_entries} new days to {log_path}")
    else:
        print(f"OK: no new data to log (all {len(days)} days already exist)")


if __name__ == "__main__":
    main()
