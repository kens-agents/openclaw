#!/usr/bin/env python3
"""
10-day-weather.py — Fetch the Wunderground 10-day forecast for a location and
cache it to 10-day-weather.json.

Design:
  - Pulls the public forecast page (no API key, no paid tier).
  - Extracts the forecast from the `#app-root-state` JSON blob in the HTML.
  - Writes a small, readable JSON cache so chat requests can read the cached
    data instead of hitting the server every time.
  - Safe to run on a daily cron; it only fetches once per run.

Usage:
  python3 10-day-weather.py                 # uses default location below
  python3 10-day-weather.py --url "<wu url>" --out 10-day-weather.json

Why not hammer the server: the cron runs this ONCE per day. When Ken asks for
the forecast in chat, Bert reads the cached JSON instead of re-fetching.
"""

import argparse
import json
import re
import sys
import time
import urllib.request
from datetime import UTC, date, datetime, timedelta
from pathlib import Path

# --- Default location: Pleasant Garden, NC ---
DEFAULT_URL = "https://www.wunderground.com/forecast/us/nc/pleasant-garden/27313"
# Always resolve relative to this script's directory, so output lands in
# scripts/weather/ regardless of the current working directory.
DEFAULT_OUT = str(Path(__file__).resolve().parent / "10-day-weather.json")

UA = (
    "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 "
    "(KHTML, like Gecko) Chrome/126.0 Safari/537.36"
)
HEADERS = {"User-Agent": UA, "Accept-Language": "en-US,en;q=0.9"}

ICON = {
    26: "⛅",
    30: "☀️",
    31: "🌙",
    32: "☀️",
    33: "🌤️",
    34: "⛅",
    35: "🌧️",
    36: "🔥",
    4: "⛈️",
    5: "⛈️",
    6: "🌧️",
    7: "🌧️",
    8: "🌦️",
    9: "🌧️",
    10: "🌧️",
    11: "🌧️",
    12: "🌧️",
    13: "❄️",
    14: "🌨️",
    15: "❄️",
    16: "❄️",
    17: "🌨️",
    18: "🌧️",
    19: "🌨️",
    20: "🌫️",
    21: "🌁",
    22: "🌫️",
    23: "🌧️",
    24: "🌧️",
    25: "⛈️",
    27: "🌧️",
    28: "🌧️",
    29: "🌧️",
    37: "⛈️",
    38: "⛈️",
    39: "🌧️",
    40: "🌧️",
    41: "❄️",
    42: "🌨️",
    43: "❄️",
    44: "⛅",
    45: "🌧️",
    46: "🌨️",
    47: "⛈️",
}
WORDS = [
    ("thunder", "⛈️"),
    ("storm", "⛈️"),
    ("shower", "🌦️"),
    ("rain", "🌧️"),
    ("drizzle", "🌦️"),
    ("snow", "❄️"),
    ("cloud", "☁️"),
    ("clear", "🌕"),
    ("sun", "☀️"),
    ("mostly sunny", "🌤️"),
    ("partly", "⛅"),
    ("mainly clear", "🌕"),
    ("few clouds", "🌤️"),
    ("fog", "🌫️"),
    ("overcast", "☁️"),
]


def emoji_for(icon, narrative):
    if isinstance(icon, (int, float)) and int(icon) in ICON:
        return ICON[int(icon)]
    n = (narrative or "").lower()
    for word, e in WORDS:
        if word in n:
            return e
    return "🌡️"


def fetch_html(url):
    req = urllib.request.Request(url, headers=HEADERS)
    with urllib.request.urlopen(req, timeout=30) as resp:
        return resp.read().decode("utf-8", errors="replace")


def fetch_html_with_retries(url, attempts=3, delays=(5, 15)):
    """Fetch with retry/backoff — Wunderground occasionally times out
    transiently (e.g. cron run 2026-08-25 06:30), which used to leave the
    cache stale until the next scheduled run."""
    last_err = None
    for i in range(attempts):
        try:
            return fetch_html(url)
        except Exception as e:
            last_err = e
            if i < attempts - 1:
                delay = delays[i] if i < len(delays) else 15
                print(
                    f"WARN: attempt {i + 1}/{attempts} failed ({e}); "
                    f"retrying in {delay}s",
                    file=sys.stderr,
                )
                time.sleep(delay)
    raise last_err


def extract_state(html):
    m = re.search(r'id="app-root-state"[^>]*>(.*?)</script>', html, re.S)
    if not m:
        raise ValueError("app-root-state script block not found")
    return json.loads(m.group(1))


def find_daily_block(state):
    candidates = []

    def walk(obj, depth=0):
        if depth > 10:
            return
        if isinstance(obj, dict):
            dow = obj.get("dayOfWeek")
            tmax = obj.get("calendarDayTemperatureMax")
            if isinstance(dow, list) and isinstance(tmax, list) and 5 <= len(dow) <= 15:
                score = sum(
                    k in obj
                    for k in [
                        "iconCode",
                        "narrative",
                        "precipChance",
                        "calendarDayTemperatureMin",
                    ]
                )
                candidates.append((score, len(dow), obj))
            for v in obj.values():
                walk(v, depth + 1)
        elif isinstance(obj, list):
            for it in obj:
                walk(it, depth + 1)

    walk(state)
    if not candidates:
        return None
    candidates.sort(key=lambda x: (-x[0], -x[1]))
    return candidates[0][2]


def build_forecast(block):
    dow = block.get("dayOfWeek", [])
    # Use the forecast-specific values first; they match what Wunderground displays.
    # calendarDay* values can be off by one day relative to the daily forecast.
    tmax = block.get("temperatureMax") or block.get("calendarDayTemperatureMax") or []
    tmin = block.get("temperatureMin") or block.get("calendarDayTemperatureMin") or []
    narr = block.get("narrative") or block.get("wxPhraseLong") or []
    icon = block.get("iconCode") or block.get("daypartIconCode") or []

    # The page only gives day-of-week names, not dates. Derive the date by
    # walking forward from today: day[0] == today, day[1] == tomorrow, etc.
    today = date.today()

    days = []
    # Wunderground returns up to 11 days, but the website displays 10.
    # Truncate to 10 so the skill name "10-day forecast" stays accurate.
    for i in range(min(len(dow), 10)):

        def g(lst):
            return lst[i] if isinstance(lst, list) and i < len(lst) else None

        d = today + timedelta(days=i)
        emoji = emoji_for(g(icon), g(narr))
        days.append(
            {
                "emoji": emoji,
                "day": g(dow),
                "date_us": d.strftime("%a %-m/%-d"),
                "low_f": g(tmin),
                "high_f": g(tmax),
                "narrative": g(narr),
            }
        )
    return days


def main():
    ap = argparse.ArgumentParser(description="Cache Wunderground 10-day forecast.")
    ap.add_argument("--url", default=DEFAULT_URL, help="Wunderground forecast URL")
    ap.add_argument("--out", default=DEFAULT_OUT, help="Output JSON path")
    args = ap.parse_args()

    try:
        html = fetch_html_with_retries(args.url)
    except Exception as e:
        print(f"ERROR: fetch failed after retries: {e}", file=sys.stderr)
        sys.exit(1)

    try:
        state = extract_state(html)
    except Exception as e:
        print(f"ERROR: could not parse app-root-state: {e}", file=sys.stderr)
        sys.exit(1)

    block = find_daily_block(state)
    if not block:
        print("ERROR: no daily forecast block found in page state", file=sys.stderr)
        sys.exit(1)

    days = build_forecast(block)
    cache = {
        "location": args.url,
        "source": "Wunderground (public page, app-root-state JSON)",
        "fetched_at": datetime.now(UTC).isoformat(),
        "days": days,
    }

    with open(args.out, "w", encoding="utf-8") as f:
        json.dump(cache, f, indent=2, ensure_ascii=False)

    print(f"OK: cached {len(days)} days to {args.out}")


if __name__ == "__main__":
    main()
