# scripts/

Reusable utility scripts, organized by domain. Each subfolder contains a
script plus any data/cache files it owns.

## Layout

- `weather/` — 10-day forecast cache for Pleasant Garden, NC.
  - `10-day-weather.py` — fetches the Wunderground public forecast page,
    extracts the `#app-root-state` JSON, and writes `10-day-weather.json`
    (script-relative, so it always lands here regardless of cwd). No API key.
  - `10-day-weather.json` — cached forecast (11 days). Refreshed daily by the
    `10-day-weather-cache` cron at 06:30 America/New_York.
  - **Chat rule:** ask Bert for "weather"/"forecast" and he reads the cached
    JSON (emoji list). He only re-runs the script if the cache is missing or
    older than 24h. Don't hit the server on every request.
- `backup/usb/` — USB thumb drive full backup (disaster recovery).
  - `openclaw_backup.py` — manifest-driven; archives `workspace/`, GPG-encrypts
    `openclaw.json`, copies to a drive under `/media/ken/`. Defaults to
    `--dry-run`. See `backup/usb/README.md` for details + restore steps.
  - `backup-manifest.json` — lists exactly what to back up.
  - `README.md` — full documentation + restore procedure.
- `backup/github/` — hourly GitHub brain-repo sync (kens-agents/openclaw-workspace).
  - `hourly_github_backup.sh` — commits + pushes uncommitted workspace changes
    (no-op when clean; uses workspace noreply git identity). Run by the
    `hourly-github-backup` cron at :05 past every hour. Silent unless it fails.
- `memory/` — memory maintenance tooling.
  - `promote_scan.py` — scans `memory/*.md` (last 7 days) for durable-fact
    candidates not yet in MEMORY.md; report-only (never edits). Appends a line
    to `scan-log.jsonl` per run. Run by the `memory-promote-scan` cron at
    10:00/15:00/21:00 America/New_York.
  - `scan-log.jsonl` — run trail (ts, candidate count, status). Rotatable
    later (see IDEAS.md 001).
- `hostinger/` — read-only **Hostinger Domains MCP server** (exposes Ken's
  domain portfolio to OpenClaw as tools `list_domains` and `get_domain_details`).
  - `hostinger-domains-mcp-server.js` — the server (ESM, stdio transport). Reads
    the API token from `pass` (`hostinger-api-token`) at startup; never hardcoded.
  - `package.json` / `package-lock.json` — ESM project; deps `@modelcontextprotocol/sdk` + `zod`.
  - `hostinger-openapi-1.8.0.json` — official Hostinger OpenAPI spec (reference).
  - `README.md` — full documentation: API, Cloudflare User-Agent gotcha, dedup
    labeling, how it's registered in OpenClaw, and how to remove it.
  - Wired via `openclaw mcp add hostinger ... --transport stdio`. Read-only by
    construction (GET tools only). `node_modules/` is excluded from the USB backup.

## Conventions

- One subfolder per domain (e.g. `weather/`, `hostinger/`, `memory/`).
- Backup scripts live under `backup/` split by target: `backup/usb/` (drive),
  `backup/github/` (remote repo).
- Each subfolder owns its script(s) and any local data/cache files.
- Scripts should be safe to run on a schedule (fetch once, cache locally).
- Prefer caching + on-demand reads over live fetches in chat.
