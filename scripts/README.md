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
- `hostinger/` — **Hostinger tools** (official MCP server + Agentic Mail CLI wrapper).
  - Official MCP server (`hostinger-api-mcp`) installed via npm-global, wired into OpenClaw
    as `hostinger-api` via stdio transport. 268 tools: domains, DNS, hosting, VPS, billing,
    mail provisioning, WordPress, ecommerce. Tool subset exposed via include filter.
    Auth via `HOSTINGER_API_TOKEN` env var (from `pass show hostinger-api-token`).
  - `email-api/` — Hostinger Agentic Mail CLI wrapper (day-to-day email for `agents@kendawson.cloud`).
    - `hostinger_mail.py` — CLI wrapper with subcommands: `account`, `folders list`,
      `messages list/read/get/send/delete/move/search/flags`, `webhooks list`. All
      commands output JSON. Same pattern as `scripts/nextcloud.js`.
    - `test_api.py` — diagnostic script; verifies API connectivity, prints raw
      response fields. Keep for troubleshooting.
    - `hostinger-mail-api.json` — official Hostinger Mail API OpenAPI spec (104KB).
      Reference for endpoint details, request/response schemas, field names.
    - `signature.txt` — outgoing email signature (MANDATORY for human recipients).
    - `requirements.txt` — `hostinger-mail-api>=1.15.0`.
    - `.venv/` — Python venv (LMDE blocks system-wide pip). Excluded from
      git/USB backups (regeneratable from `requirements.txt`).
    - Auth via `pass show hostinger-api-token-email` (scoped to this mailbox).
      NOT `hostinger-api-token` (that's for the general MCP server).
    - `README.md` — full documentation, usage examples, safety rules.
- `old-mcp-code/` — **Deprecated** custom Hostinger domains MCP server (3 read-only tools).
  Kept for reference only. Replaced by official `hostinger-api-mcp` on 2026-07-24.
  Do NOT re-register.

## Conventions

- One subfolder per domain (e.g. `weather/`, `hostinger/`, `memory/`).
- Backup scripts live under `backup/` split by target: `backup/usb/` (drive),
  `backup/github/` (remote repo).
- Each subfolder owns its script(s) and any local data/cache files.
- Scripts should be safe to run on a schedule (fetch once, cache locally).
- Prefer caching + on-demand reads over live fetches in chat.
