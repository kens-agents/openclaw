# scripts/

Reusable utility scripts, organized by domain. Each subfolder contains a
script plus any data/cache files it owns.

## Layout

- `weather/` — 10-day forecast cache for Pleasant Garden, NC.
  - `10-day-weather.py` — fetches the Wunderground public forecast page,
    extracts the `#app-root-state` JSON, and writes `10-day-weather.json`.
    No API key required.
  - `10-day-weather.json` — cached forecast (11 days). Refreshed daily by the
    `10-day-weather-cache` cron at 06:30 America/New_York.
  - **Chat rule:** ask Bert for "weather"/"forecast" and he reads the cached
    JSON (emoji list). He only re-runs the script if the cache is missing or
    older than 24h. Don't hit the server on every request.
- `backup/` — backs up the agent's restore-critical state to a removable drive.
  - `openclaw_backup.py` — manifest-driven; archives `workspace/`, GPG-encrypts
    `openclaw.json`, copies to a drive under `/media/ken/`. Defaults to
    `--dry-run`. See `backup/README.md` for details and restore steps.
  - `backup-manifest.json` — lists exactly what to back up.
  - `backup/README.md` — full documentation + restore procedure.

## Conventions

- One subfolder per domain (e.g. `weather/`, `stocks/`, `calendar/`).
- Each subfolder owns its script(s) and any local data/cache files.
- Scripts should be safe to run on a schedule (fetch once, cache locally).
- Prefer caching + on-demand reads over live fetches in chat.
