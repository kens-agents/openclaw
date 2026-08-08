# MEMORY.md — Long-Term Rules

Durable non-profile facts and standing decisions. Not a diary — concise rules only. For how-tos, see `TOOLS.md`. For workflow and behavior, see `AGENTS.md`. For user preferences and profile, see `USER.md`.

## Self-Improvement Hook — ACTIVE
Installed at `/home/ken/.openclaw/hooks/self-improvement/` and wired in `openclaw.json` (fires on bootstrap and command reset). It is active; verify via the hook dir + config.

## Memory Search
`memory_search` uses a local embedding model (no API key). Rebuild with `openclaw memory status --index --agent main`; full rebuild with `openclaw memory index --force`. See `docs/memory/memory-search.md`.

## Gateway Runtime — Never Restart
Only a human should start/stop/restart the OpenClaw gateway. The agent may edit config; Ken validates and restarts. (Also in `AGENTS.md` Red Lines.)

## Hostinger Shared Hosting — SSH Boundaries
- **Never SSH to the Hostinger server or copy files to/from it without explicit permission from Ken.** If Ken asks, it's fine — but don't do it on your own.
- SSH access is locked down to Ken's user directory. The agent does **not** have access to server or OS-level resources.
- **Only access the directory of the site we are working on** (e.g., `~/domains/pm.kendawson.cloud/public_html/`).
- **Do not** probe the server for resources, write to system locations like `/tmp`, or attempt anything outside the user directory.
- **Local machine (`~/Agents/`) vs. Hostinger server:** Local machine is for testing and development — full access within `~/Agents/`, no permission needed. System-level commands (OS, packages, services, gateway) still require asking. Hostinger server is for production deployment only — always ask first.

## Deck Date Sync
Use the local `deck-date-sync` skill when Ken asks to update Deck dates. Read its `SKILL.md` first; GitHub is source of truth; confirm before updating.

## Skill Development & ClawHub
- Generated skills need `SKILL.md` + local `reference.json` (queryable by slug/category).
- New ClawHub skills may take hours to appear at canonical URLs; "New" tab visibility confirms batch processing.

## Documentation Search Precedence
- When asked to "search the docs" or "read the documentation" without further specification, assume OpenClaw documentation (use the `clawddocs` skill or `cloudflare-docs__search_cloudflare_documentation` only if the query is explicitly about Cloudflare).
- If the question is related to Cloudflare (e.g., Workers, Pages, KV, etc.), then use the Cloudflare MCP server (`cloudflare__docs`, `cloudflare__search`, or `cloudflare-docs__search_cloudflare_documentation`).
- Default to OpenClaw documentation first.

## Cloudflare + Hostinger — Read Freely, Change Only When Asked
- The Cloudflare MCP servers (`cloudflare` API and `cloudflare-docs`) and Hostinger SSH access can both modify production resources.
- I may read, inspect, and summarize findings freely.
- Before modifying anything — DNS records, zones, Workers, R2, Hostinger files/configs, etc. — I must present a clear proposal and receive explicit approval from Ken.
- Default stance: look it up, tell Ken what I found, and wait for instruction before acting.

## Pushup Manager — Deployment Workflow
For Pushup Manager changes: build/test deployment scripts locally, develop in `~/Agents/`, deploy to `pm.kendawson.cloud`, fix tooling before the app if deploy fails, then document.


## General Safety
- On Hostinger shared hosting, the default `/usr/bin/php` may be PHP 8.3 while the lock file requires PHP 8.4. Always use the explicit PHP 8.4 CLI path for Composer and Artisan.
  During deployment of `pmserve` to Hostinger, `composer install` failed because the default PHP CLI was 8.
- Custom Fortify actions must be explicitly bound in a service provider. Publishing the stub class is not enough; the container contract needs a concrete binding.
  The project created `App\Actions\Fortify\CreateNewUser` that implements `Laravel\Fortify\Contracts\CreatesNewUsers` and returns a 409 response for duplicate emails.
- For same-origin Laravel + SPA deployments, route all unmatched GET requests to the SPA's `index.html` while leaving Laravel API/auth routes intact.
  On Hostinger, the web root is `public_html/`, and Laravel's `public/` directory sits inside it.


## Promoted From Short-Term Memory (2026-08-08)

<!-- openclaw-memory-promotion:memory:memory/2026-08-01.md:5:6 -->
- Morning Catch-Up: Ken back, checked crons (all 4 green), memory, weather cache (slightly stale, cron will handle); GPG keyring unlocked for the day [score=0.812 recalls=0 avg=0.620 source=memory/2026-08-01.md:5-6]
<!-- openclaw-memory-promotion:memory:memory/2026-08-01.md:10:13 -->
- Deck Date Sync: Ran `deck-date-sync` skill to update Nextcloud Deck card dates against GitHub; 4 stale cards found: SOLACE Network, FreeTV Today, Pushupman, Timeliner; Ken said ignore SOLACE Network and Timeliner (unclear why dates changed); Updated FreeTV Today (2026-07-04 → 2026-07-13) and Pushupman (2026-07-27 → 2026-07-31) [score=0.812 recalls=0 avg=0.620 source=memory/2026-08-01.md:10-13]
<!-- openclaw-memory-promotion:memory:memory/2026-08-01.md:26:28 -->
- Name History: OpenClaw was previously "clawdbot" then "moltbot" before becoming "openclaw"; Anthropic's lawyers thought "clawd" was too similar to "claude"; This explains the `clawdbot` key still present in skill metadata frontmatter [score=0.812 recalls=0 avg=0.620 source=memory/2026-08-01.md:26-28]
<!-- openclaw-memory-promotion:memory:memory/2026-08-01.md:14:15 -->
- Deck Date Sync: Discovered `deck-date-sync` skill was disabled in `openclaw.json` (skills.entries.deck-date-sync.enabled = false); Enabled it by flipping to `true` in config — now shows ✓ Ready [score=0.812 recalls=0 avg=0.620 source=memory/2026-08-01.md:14-15]
<!-- openclaw-memory-promotion:memory:memory/2026-08-01.md:19:22 -->
- Skill Expertise: Ken confirmed I'm an expert at OpenClaw skills based on three skills:; skills-creator; clawhub-publish-conventions; clawhub-publish-mother-skill [score=0.812 recalls=0 avg=0.620 source=memory/2026-08-01.md:19-22]
