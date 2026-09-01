---
name: 10day-forecast
description: 10-day extended weather forecast for Pleasant Garden, NC. Use when Ken asks for "10 day forecast", "extended forecast", "this week's weather", "upcoming week", "next 10 days", or "next week's weather". For current conditions or a short/now forecast, defer to OpenClaw's built-in weather skill instead.
version: 1.0.0
metadata: {"clawdbot":{"emoji":"🌤️","requires":{"bins":["python3"]}}}
---

# 10-Day Forecast
**⚠️ STATUS: FETCHING DISABLED.** The Wunderground scraper is currently blocked by server-side bot detection. Do not attempt to run `fetch.py`.


Render the cached 10-day extended forecast for Pleasant Garden, NC. Do NOT fetch live data per request — read the local cache.

## When to use this skill

| User says... | Do this |
|--------------|---------|
| "10 day forecast" / "10-day forecast" / "10 day" | Use this skill |
| "extended forecast" | Use this skill |
| "this week's weather" / "this week" | Use this skill |
| "upcoming week" | Use this skill |
| "next 10 days" | Use this skill |
| "next week's weather" | Use this skill |
| "what's the weather now?" / "will it rain today?" | Defer to built-in `weather` skill (current conditions, not extended) |

## How it works

- `{baseDir}/fetch.py` scrapes Wunderground's public 10-day page (no API key) and extracts the `#app-root-state` JSON blob.
- Result is cached to `{baseDir}/10-day-weather.json` with per-day fields: `emoji`, `day`, `date_us` (e.g. "Thu 7/16"), `low_f`, `high_f`, `narrative`. `precip_chance` is intentionally excluded. The source feed may return 11 days, but we truncate to 10 so the skill name stays accurate.
- A daily cron (`10-day-weather-cache`, 06:30 America/New_York) refreshes the cache by running `{baseDir}/fetch.py`.

## Chat behavior

1. When Ken asks for the 10-day forecast, **check cache freshness first:**
   - Read `{baseDir}/10-day-weather.json`.
   - If the file is **missing**, OR `fetched_at` is **> 24 hours old**, run `python3 {baseDir}/fetch.py` to refresh it, then re-read the file.
2. **Render the forecast as an emoji table** with columns in this exact order:
   - (blank — emoji column, no header)
   - `day`
   - `date_us`
   - `high_f` / `low_f`
   - `narrative`
3. **Do NOT mention the cache, its age, fetch dates, or the refresh process.** Ken considers that narration noise. Output only the forecast.
4. If the fetch fails and a stale cache exists, fall back to the stale cache rather than returning no forecast.

## Files (self-contained in this skill dir)

- `fetch.py` — fetcher/scraper (writes `10-day-weather.json` next to itself)
- `10-day-weather.json` — cache (regenerable; excluded from git backup)
