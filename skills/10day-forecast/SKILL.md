---
name: 10day-forecast
description: Renders a 10-day extended weather forecast for any location from a local cache. Use when Ken asks for "10 day forecast", "extended forecast", "this week's weather", "upcoming week", "next 10 days", "next week's weather", or "what's the weather going to be like". For current conditions or a now/short forecast, defer to OpenClaw's built-in weather skill instead.
version: 1.4.0
metadata: {"openclaw":{"emoji":"🌤️","requires":{"bins":["python3"],"env":["OPENWEATHER_API_KEY"]},"primaryEnv":"OPENWEATHER_API_KEY"}}
---

# 10-Day Forecast

Render a 10-day extended weather forecast for any location by reading the local cache. The cache is refreshed on demand by a small Python script that calls OpenWeatherMap's One Call 4.0 API.

## Onboarding (one-time setup)

This skill needs three environment values: an OpenWeatherMap API key, your latitude, and your longitude. All three are wired through `openclaw.json` so the operator never has to edit a script.

### 1. Get an OpenWeatherMap API key

1. Create a free account at <https://home.openweathermap.org/users/sign_up>.
2. After signing in, go to <https://home.openweathermap.org/api_keys> and copy your default key (or create a new one named however you like).
3. **Important — activate the One Call API 4.0 subscription.** Your account has a basic free tier, but the One Call 4.0 endpoint requires a separate "One Call by Call plan" subscription, even for the free 1,000-calls-per-day tier. From your account page, find the "One Call API 4.0" subscription and click **Subscribe**. You'll be asked for a credit card on file. OWM does not charge the card while you stay under 1,000 calls/day; the card is only required for verification. (Source: [OWM pricing FAQ](https://openweathermap.org/price), Home Assistant integration docs, multiple third-party tutorials.)
4. **Wait ~2 hours** after subscribing before your key starts returning data on the One Call endpoint. New keys hit a 401 "Please note that using One Call 4.0 requires a separate subscription" error until OWM finishes provisioning your access. This is a known OWM-side delay.

### 2. Find your latitude and longitude

You need your coordinates in decimal degrees (e.g. `35.96, -79.76`), not degrees/minutes/seconds.

- **Google Maps**: Right-click any spot on the map → the latitude and longitude appear at the top of the context menu, already in decimal degrees. Copy the first number (latitude) and the second (longitude, which is negative for the Americas).
- **latlongfinder.net**: Visit <https://www.latlongfinder.net/>.
- **iPhone / Android**: The pre-installed "Compass" app shows your current coordinates in decimal degrees at the bottom of the screen.

**Latitude** is always between -90 and 90. **Longitude** is always between -180 and 180. **Negative longitude = west of the Prime Meridian** (the Americas, Europe, Africa). The script validates these ranges and exits with a clear error if the values are out of bounds.

### 3. Wire it into `openclaw.json`

Add the following under your existing `skills.entries` block (or pick a fresh key if the skill isn't already declared):

```json5
{
  skills: {
    entries: {
      "10day-forecast": {
        enabled: true,
        apiKey: "PLACEHOLDER_REPLACE_AT_INSTALL",
        env: {
          OPENWEATHER_LAT: "35.96",
          OPENWEATHER_LON: "-79.76",
          OPENWEATHER_CITY_NAME: "Pleasant Garden, NC",
          // OPENWEATHER_UNITS: "imperial",  // "imperial" (default), "metric", or "standard"
        },
      },
    },
  },
}
```

**For the API key value**: paste your key directly into the `apiKey` field. This is a personal local skill — storing the key in `openclaw.json` is acceptable and supported. (For ClawHub-published skills you would use a SecretRef to keep the key out of the config file, but that requires additional operator-side setup.)

### 4. Restart OpenClaw

After editing `openclaw.json`:

```bash
openclaw gateway restart
```

(or restart manually if you don't have the CLI). The skill will then be available to chat agents.

---

## Quick Reference

| User says... | Do this |
|--------------|---------|
| "10 day forecast" / "10-day forecast" / "10 day" | Read cache; refresh if stale; render table |
| "extended forecast" | Same as above |
| "this week's weather" / "this week" | Same as above |
| "upcoming week" / "next 10 days" | Same as above |
| "next week's weather" | Same as above |
| "what's the weather now?" / "will it rain today?" | Defer to built-in `weather` skill (current/short) |
| "refresh the forecast" / "update the cache" | Run `python3 {baseDir}/fetch.py` and re-run the renderer |

## Important Rules

### Rule 1: Read the cache, do not refetch on every request

`{baseDir}/10-day-weather.json` is the source of truth at chat time. The fetcher is rate-limited (OpenWeatherMap's free tier is 1,000 calls/day) and adds a couple hundred ms of latency — neither matters when the cache is fresh.

### Rule 2: Only refresh when the cache is stale or missing

Treat the cache as fresh if `fetched_at` is less than 1 hour old at chat time. Older than that, or missing, run `python3 {baseDir}/fetch.py` (the script itself has its own 10-minute freshness check, so re-running it in a tight loop is safe). This keeps the daily call count under 25 even with frequent chat requests.

### Rule 3: Never narrate the cache, its age, or the fetch process

The renderer's output is the entire reply. Pass it through unchanged. Do not reformat, summarize, or "improve" it. Do not mention the cache, the refresh, or the API in your reply.

### Rule 4: Fall back to a stale cache rather than failing

If the cache exists but is older than 1 hour AND `fetch.py` fails (network down, API outage, key not yet activated, credit-card-on-file missing), render the stale cache anyway. An outdated forecast beats no forecast. (But: if the script fails with "Missing required environment variables", that means the user hasn't completed onboarding yet — surface the Onboarding section above in plain prose rather than rendering a forecast from the wrong location.)

### Rule 5: If the env vars are missing, do not guess a location

The script fails loudly with a list of missing env vars. Pass that message back to the user (lightly paraphrased) and point them at the Onboarding section. Never fall back to Pleasant Garden or any other hardcoded default for a user you don't know.

## How the cache works

- **Source**: OpenWeatherMap One Call 4.0 (`/data/4.0/onecall/timeline/1day`). Returns 10 days of daily data in a single request. Imperial units by default.
- **Fetcher**: `{baseDir}/fetch.py`
  - Reads `OPENWEATHER_API_KEY`, `OPENWEATHER_LAT`, `OPENWEATHER_LON`, `OPENWEATHER_CITY_NAME`, `OPENWEATHER_UNITS` from the environment (injected by OpenClaw via `skills.entries.<name>.env` and `apiKey`).
  - `OPENWEATHER_CITY_NAME` is optional; if set, the renderer uses it as the heading. If unset, the heading falls back to a generic "10 Day Weather Forecast" with no location.
  - If the cache is younger than 10 minutes, exits 0 without refetching.
  - Validates lat (-90 to 90), lon (-180 to 180), and units (`imperial` / `metric` / `standard`); fails loudly on bad values.
  - Retries transient 5xx / 429 errors with backoff; fails fast on 4xx.
- **Cache schema** (`{baseDir}/10-day-weather.json`):
  ```json
  {
    "location": {"lat": 35.96, "lon": -79.76},
    "city_name": "Pleasant Garden, NC",
    "source": "OpenWeatherMap One Call 4.0 (data/4.0/onecall/timeline)",
    "fetched_at": "<ISO-8601 timestamp>",
    "days": [
      {
        "emoji": "☀️",
        "day": "Thursday",
        "date_us": "Thu 9/3",
        "low_f": 74,
        "high_f": 100,
        "narrative": "Clear sky",
        "precip_chance": 11,
        "wind_mph": 7,
        "humidity": 36
      }
    ]
  }
  ```
- **Cache file is excluded from git** (regenerable data).

## Chat workflow

1. Check the cache file `{baseDir}/10-day-weather.json`.
2. If the file is **missing**, or `fetched_at` is **> 1 hour old**, run:
   ```bash
   python3 {baseDir}/fetch.py
   ```
3. Run the renderer and return its stdout verbatim:
   ```bash
   python3 {baseDir}/render.py
   ```
4. **Do not modify, reformat, or summarize the renderer's output.** The renderer is the source of truth for formatting. Pass it through unchanged.
5. If the renderer exits with code 1 (missing or corrupted cache), and a refresh has already failed, fall back to the stale cache if one exists. If no cache exists at all, surface the renderer's error message in plain prose to the user.
6. **Do not** mention the cache, the refresh, the fetch source, or the API call count in your reply. The renderer's footer line is part of the rendered output and stays.

## Files (self-contained in this skill dir)

- `fetch.py` — fetcher (writes `10-day-weather.json` next to itself; respects a 10-minute cache freshness check)
- `render.py` — renderer (reads the cache and outputs a markdown table; never modifies the cache)
- `10-day-weather.json` — cache (regenerable; excluded from git backup)

## Gotchas

- **OWM endpoint requires `/timeline/1day`** — the literal `1day` path segment is mandatory. `/timeline` (no suffix) returns 404 even with valid query params. The fetcher already uses the correct path; do not "simplify" it.
- **OWM One Call 4.0 requires a separate subscription** — the basic free API key does NOT work on the One Call endpoint. You must click "Subscribe" on the One Call API 4.0 plan from your account page, add a credit card, and then wait ~2 hours for the key to activate. The error message "Please note that using One Call 4.0 requires a separate subscription" means the subscription step was skipped, not that the key is wrong.
- **Workspace `.env` is blocked** — putting `OPENWEATHER_API_KEY` in a workspace-local `.env` file is silently ignored by OpenClaw (it's on the credential blocklist for security). Put the key in `~/.openclaw/.env` or directly in `openclaw.json`.
- **OpenClaw injects env vars per agent turn only** — `skills.entries.<key>.env` and `apiKey` only reach the host process during a chat agent's turn, not the gateway process globally. This is fine for our use case (the script is invoked per request) but means a long-running background process can't see them.
- **Sandboxed runs don't see the env vars** — `skills.entries.<key>.env` does not propagate into OpenClaw's sandbox. If this skill is ever run in a sandboxed context, you'll get "Missing required environment variables" even though the openclaw.json entry is correct. (The skill as currently designed doesn't run in a sandbox, so this is forward-looking.)
- **Cache schema is stable** — `emoji`, `day`, `date_us`, `low_f`, `high_f`, `narrative` are guaranteed. `precip_chance`, `wind_mph`, `humidity` are present when OWM provides them. Caches from before the OWM migration (Wunderground era) may not have the new fields; treat missing fields as "unknown" rather than zero.
