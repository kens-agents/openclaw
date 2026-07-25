# scripts/

Reusable utility scripts, organized by domain. Each subfolder contains a
script plus any data/cache files it owns.

## Layout

- `backup/usb/` — USB thumb drive full backup (disaster recovery).
  - `openclaw_backup.py` — manifest-driven; archives `workspace/`, GPG-encrypts
    `openclaw.json`, copies to a drive under `/media/ken/`. Defaults to
    `--dry-run`. See `backup/usb/README.md` for details + restore steps.
  - `backup-manifest.json` — lists exactly what to back up.
  - `backup_log.jsonl` — JSON Lines append-only log of each backup run
    (start, complete, errors, rotation). Check this for backup status/history
    instead of scanning the USB drive manually.
  - `README.md` — full documentation + restore procedure.
- `backup/github/` — hourly GitHub brain-repo sync (kens-agents/openclaw-workspace).
  - `hourly_github_backup.sh` — commits + pushes uncommitted workspace changes
    (no-op when clean; uses workspace noreply git identity). Run by the
    `hourly-github-backup` cron at :05 past every hour. Silent unless it fails.
- `backup/packages.txt` — reinstallable global packages reference for disaster
  recovery. Lists npm-global packages (hostinger-api-mcp, openclaw) and Python
  venv packages (hostinger-mail-api) with version pins and reinstall commands.
  Refresh occasionally by comparing against `npm list -g` and `pip list`.
- `memory/` — memory maintenance tooling.
  - `promote_scan.py` — scans `memory/*.md` (last 7 days) for durable-fact
    candidates not yet in MEMORY.md; report-only (never edits). Appends a line
    to `scan-log.jsonl` per run. Run by the `memory-promote-scan` cron at
    10:00/15:00/21:00 America/New_York.
  - `scan-log.jsonl` — run trail (ts, candidate count, status).
- `hostinger/` — **Hostinger tools** (official MCP server + Agentic Mail CLI wrapper).
  - Official MCP server (`hostinger-api-mcp`) installed via npm-global, wired into OpenClaw
    as `hostinger-api` via stdio transport. 268 tools: domains, DNS, hosting, VPS, billing,
    mail provisioning, WordPress, ecommerce. Tool subset exposed via include filter.
    Auth via `HOSTINGER_API_TOKEN` env var (from `pass show hostinger-api-token`).
  - `hostinger-openapi-1.8.0.json` — General Hostinger API OpenAPI spec (570KB, 173 endpoints).
    Reference for domains, DNS, hosting, VPS, billing. Latest version always at
    https://developers.hostinger.com.
  - `README.md` — consolidated Hostinger docs: architecture, disaster recovery,
    token separation, API reference, three-layer API structure.
  - `email-api/` — Hostinger Agentic Mail CLI wrapper (day-to-day email for `agents@kendawson.cloud`).
    - `hostinger_mail.py` — CLI wrapper with subcommands: `account`, `folders list`,
      `messages list/read/get/send/delete/move/search/flags`, `webhooks list`. All
      commands output JSON. Same pattern as `scripts/nextcloud.js`.
    - `test_api.py` — diagnostic script; verifies API connectivity, prints raw
      response fields. Keep for troubleshooting.
    - `hostinger-mail-api.json` — Hostinger Mail API OpenAPI spec (104KB, 18 endpoints).
      Reference for message operations. Latest version always at https://api.mail.hostinger.com.
    - `signature.txt` — outgoing email signature (MANDATORY for human recipients).
    - `requirements.txt` — `hostinger-mail-api>=1.15.0`.
    - `.venv/` — Python venv (LMDE blocks system-wide pip). Excluded from
      git/USB backups (regeneratable from `requirements.txt`).
    - Auth via `pass show hostinger-api-token-email` (scoped to this mailbox).
      NOT `hostinger-api-token` (that's for the general MCP server).
    - `README.md` — full documentation, usage examples, safety rules.

## Also see

- **Weather/forecast scripts** live in the skill directory:
  `skills/10day-forecast/` (fetch.py + cached JSON). Not in `scripts/`.
- **Old Hostinger MCP code** (deprecated, 3 read-only domain tools) has been
  archived and removed. The official `hostinger-api-mcp` npm package replaces it.

## Conventions

- One subfolder per domain (e.g. `backup/`, `hostinger/`, `memory/`).
- Backup scripts live under `backup/` split by target: `backup/usb/` (drive),
  `backup/github/` (remote repo).
- Each subfolder owns its script(s) and any local data/cache files.
- Scripts should be safe to run on a schedule (fetch once, cache locally).
- Prefer caching + on-demand reads over live fetches in chat.
