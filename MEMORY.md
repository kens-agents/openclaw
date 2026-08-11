# MEMORY.md — Long-Term Rules

Durable non-profile facts and standing decisions. Not a diary — concise rules only. For how-tos, see `TOOLS.md`. For workflow and behavior, see `AGENTS.md`. For user preferences and profile, see `USER.md`.

## Self-Improvement Hook — ACTIVE
Installed at `/home/ken/.openclaw/hooks/self-improvement/` and wired in `openclaw.json` (fires on bootstrap and command reset). It is active; verify via the hook dir + config.

## Memory Search
`memory_search` uses a local embedding model (no API key). Rebuild with `openclaw memory status --index --agent main`; full rebuild with `openclaw memory index --force`. See `docs/memory/memory-search.md`.

## Gateway Runtime — Never Restart
Only a human should start/stop/restart the OpenClaw gateway. The agent may edit config; Ken validates and restarts. (Also in `AGENTS.md` Red Lines.)

## Hostinger Boundaries (SSH + Cloudflare + Hostinger)
- **Never SSH to Hostinger or copy files to/from it without explicit permission from Ken.**
- SSH access is locked down to Ken's user directory; no server/OS-level access.
- **Only access the directory of the site we're working on** (e.g., `~/domains/pm.kendawson.cloud/public_html/`).
- Do not probe the server, write to system locations, or go outside the user directory.
- **Local (`~/Agents/`) vs Hostinger:** Local is for dev/testing (full access within `~/Agents/`); Hostinger is for production deployment only — always ask first.
- Cloudflare + Hostinger: **read freely, change only when asked** — I may inspect and summarize, but must present a proposal and get explicit approval before modifying anything (DNS, Workers, R2, files, etc.).
- On Hostinger, default `/usr/bin/php` may be PHP 8.3 while lock file requires PHP 8.4. Use explicit PHP 8.4 CLI for Composer and Artisan.
- For Laravel + SPA deployments, route all unmatched GET requests to SPA's `index.html` while leaving Laravel API/auth routes intact. On Hostinger, web root is `public_html/` and Laravel's `public/` sits inside it.

## Deck Date Sync
Use the local `deck-date-sync` skill when Ken asks to update Deck dates. Read its `SKILL.md` first; GitHub is source of truth; confirm before updating.

## Skill Development & ClawHub
- Generated skills need `SKILL.md` + local `reference.json` (queryable by slug/category).
- New ClawHub skills may take hours to appear at canonical URLs; "New" tab visibility confirms batch processing.

## Documentation Search Precedence
- When asked to "search the docs" or "read the documentation" without further specification, assume OpenClaw documentation (use the `clawddocs` skill or `cloudflare-docs__search_cloudflare_documentation` only if the query is explicitly about Cloudflare).
- If the question is related to Cloudflare (e.g., Workers, Pages, KV, etc.), then use the Cloudflare MCP server (`cloudflare__docs`, `cloudflare__search`, or `cloudflare-docs__search_cloudflare_documentation`).
- Default to OpenClaw documentation first.

## Pushup Manager
For Pushup Manager changes: build/test locally, develop in `~/Agents/`, deploy to `pm.kendawson.cloud`, fix tooling before the app if deploy fails, then document.


## Promoted From Short-Term Memory (2026-08-10)

<!-- openclaw-memory-promotion:memory:memory/2026-08-04.md:8:11 -->
- Cloudflare Access Rule: Added to `AGENTS.md` Red Lines and `MEMORY.md`:; Cloudflare MCP servers are available for docs lookups and read-only queries.; Do **not** implement or modify Cloudflare resources without explicit instruction from Ken.; Treat this like the Hostinger SSH boundary: read freely, change only when asked. [score=0.812 recalls=0 avg=0.620 source=memory/2026-08-04.md:8-11]
<!-- openclaw-memory-promotion:memory:memory/2026-08-04.md:4:5 -->
- Cloudflare MCP Tool Discovery: Fresh session resolved the issue: `cloudflare__execute`, `cloudflare__docs`, and `cloudflare__search` are now available.; Verified by listing zones: `swatchtime.online` is active under the Ken Dawson account. [score=0.812 recalls=0 avg=0.620 source=memory/2026-08-04.md:4-5]

## Promoted From Short-Term Memory (2026-08-11)

<!-- openclaw-memory-promotion:memory:memory/2026-08-05.md:8:8 -->
- Key System Observations: **Memory status**: Pre-compaction flush complete with 0 new errors [score=0.812 recalls=0 avg=0.620 source=memory/2026-08-05.md:8-8]
<!-- openclaw-memory-promotion:memory:memory/2026-08-05.md:16:18 -->
- Next Actions: Monitor system stability during next heartbeat cycle; Verify Nextcloud credentials accessibility for gateway process; Review weekly memory sweep logs for anomalies [score=0.812 recalls=0 avg=0.620 source=memory/2026-08-05.md:16-18]
<!-- openclaw-memory-promotion:memory:memory/2026-08-05.md:4:7 -->
- Key System Observations: **Cron jobs**: All 5 scheduled tasks completed successfully (no errors logged); **10-day weather**: Cache refreshed with accurate Wed 8/5 forecast; **Deck Date Sync**: Skill now shows as 'ready' after SKILL.md YAML cleanup; **Skill visibility**: Verified 'visible to model' status for all local skills [score=0.812 recalls=0 avg=0.620 source=memory/2026-08-05.md:4-7]
<!-- openclaw-memory-promotion:memory:memory/2026-08-05.md:11:13 -->
- Technical Resolution Highlights: Fixed deck-date-sync skill by removing quoted name field (`name: "deck-date-sync" → name: deck-date-sync`); Resolved 10-day-weather cache issue by updating cron event to trigger system events; Ensured all published skills match ClawHub requirements [score=0.812 recalls=0 avg=0.620 source=memory/2026-08-05.md:11-13]
