#!/usr/bin/env python3
"""
render.py — Render the cached 10-day forecast as a markdown table.

This is the "display" half of the skill. The LLM decides *when* to invoke
the skill (intent matching), but the renderer controls *how* the output
looks. That gives consistent formatting across models and removes any
chance of the model reformatting, omitting, or "improving" the data.

Behavior:
  - Reads `{baseDir}/10-day-weather.json` (the cache).
  - If the cache is missing, exits 1 with a clear error.
  - Outputs a markdown table on stdout.
  - Read-only: never modifies the cache. Refresh is handled by `fetch.py`
    and orchestrated by the SKILL.md chat workflow.

Usage:
  python3 render.py
"""

import json
import sys
from pathlib import Path

CACHE_FILENAME = "10-day-weather.json"


def location_label(loc):
    """Format the location block from the cache as a human-readable string."""
    if not isinstance(loc, dict):
        return "Unknown location"
    lat = loc.get("lat")
    lon = loc.get("lon")
    if lat is None or lon is None:
        return "Unknown location"
    return f"{lat}, {lon}"


def render(cache):
    days = cache.get("days") or []
    if not days:
        raise ValueError("Cache has no `days` array")

    loc = location_label(cache.get("location"))
    source = cache.get("source", "OpenWeatherMap")
    fetched_at = cache.get("fetched_at", "unknown")

    # Build rows
    rows = []
    for d in days:
        emoji = d.get("emoji", "🌡️")
        day = d.get("day", "")
        date_us = d.get("date_us", "")
        hi = d.get("high_f")
        lo = d.get("low_f")
        hl = f"{hi}° / {lo}°" if hi is not None and lo is not None else "—"
        narrative = d.get("narrative", "")
        pop = d.get("precip_chance")
        if isinstance(pop, (int, float)) and pop >= 30:
            narrative = f"{narrative} (💧 {pop}%)"
        rows.append((emoji, day, date_us, hl, narrative))

    # Column widths
    widths = [0, 0, 0, 0, 0]
    headers = ("", "Day", "Date", "High / Low", "Conditions")
    for i, row in enumerate(rows):
        for j, cell in enumerate(row):
            widths[j] = max(widths[j], len(str(cell)))
    for j, h in enumerate(headers):
        widths[j] = max(widths[j], len(h))

    def fmt_row(cells):
        return "| " + " | ".join(str(c).ljust(widths[i]) for i, c in enumerate(cells)) + " |"

    out = []
    out.append(f"**10-day forecast for {loc}**")
    out.append("")
    out.append(fmt_row(headers))
    out.append(fmt_row(tuple("-" * w for w in widths)))
    for row in rows:
        out.append(fmt_row(row))
    out.append("")
    out.append(f"_Source: {source}. Cached at {fetched_at}._")
    return "\n".join(out)


def main():
    cache_path = Path(__file__).resolve().parent / CACHE_FILENAME
    try:
        with open(cache_path, "r", encoding="utf-8") as f:
            cache = json.load(f)
    except FileNotFoundError:
        print(
            f"ERROR: cache file not found at {cache_path}. "
            f"Run `python3 {Path(__file__).resolve().parent / 'fetch.py'}` first.",
            file=sys.stderr,
        )
        sys.exit(1)
    except json.JSONDecodeError as e:
        print(f"ERROR: cache file is not valid JSON: {e}", file=sys.stderr)
        sys.exit(1)

    try:
        print(render(cache))
    except Exception as e:
        print(f"ERROR: could not render forecast: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
