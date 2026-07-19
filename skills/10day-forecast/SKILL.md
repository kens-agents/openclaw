---
name: 10day-forecast
description: 10-day extended weather forecast for Pleasant Garden, NC. Use when Ken asks for "10 day forecast", "extended forecast", "this week's weather", "upcoming week", "next 10 days", or "next week's weather". For current conditions or a short/now forecast, defer to OpenClaw's built-in weather skill instead.
version: 1.0.0
metadata: {"clawdbot":{"emoji":"🌤️","requires":{"bins":["python3"]}}}
---

# 10-Day Forecast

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
- Result is cached to `{baseDir}/10-day-weather.json` with per-day fields: `emoji`, `day`, `date_us` (e.g. "Thu 7/16"), `low_f`, `high_f`, `narrative`. `precip_chance` is intentionally excluded.
- A daily cron (`10-day-weather-cache`, 06:30 America/New_York) refreshes the cache by running `{baseDir}/fetch.py`.

## Chat behavior

1. When Ken asks for the 10-day forecast, **read `{baseDir}/10-day-weather.json` and render the emoji list.** Do NOT re-fetch the server.
2. Only run `{baseDir}/fetch.py` manually if the cache file is **missing** OR `fetched_at` is **> 24h old**.
3. **Do all cache-check/refresh logic internally — just output the forecast.** Do NOT mention the cache, its age, fetch dates, or the refresh process in chat. Result-only; Ken considers that narration noise.

## Files (self-contained in this skill dir)

- `fetch.py` — fetcher/scraper (writes `10-day-weather.json` next to itself)
- `10-day-weather.json` — cache (regenerable; excluded from git backup)
