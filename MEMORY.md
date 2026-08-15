# MEMORY.md — Long-Term Rules
Durable facts & standing rules (not a diary). See `TOOLS.md` for how-tos, `AGENTS.md` for workflow, `USER.md` for preferences.

## Self-Improvement Hook — ACTIVE
Installed at `~/.openclaw/hooks/self-improvement/` and wired in `openclaw.json` (fires on bootstrap/reset). Active; verify via hook dir + config.

## Memory Search
Local embedding model (no API key). Rebuild index with `openclaw memory status --index --agent main` or `openclaw memory index --force`. See `docs/memory/memory-search.md`.

## Gateway Runtime — Never Restart
Only humans can start/stop/restart gateway. Agent edits config; Ken validates/restarts (see `AGENTS.md` Red Lines)

## Hostinger Boundaries
- No SSH/file copy without Ken's permission.
- Only access the site's working directory.
- Local (`~/Agents/`): dev/test; Hostinger: prod only — ask first.
- Cloudflare + Hostinger: read only; change when approved.
- On Hostinger: use PHP 8.4 CLI for Composer/Artisan.
- For Laravel + SPA: route unmatched GETs to SPA index.html.

## Deck Date Sync
Use `deck-date-sync` skill to update Deck dates (confirm GitHub is source of truth).

## Skill Development & ClawHub
- Skills need `SKILL.md` + `reference.json` (queryable by slug/category).
- New ClawHub skills appear at canonical URLs; "New" tab shows batch processing.

## Documentation Search Precedence
- General docs: `clawddocs` skill.
- Cloudflare queries: Cloudflare MCP server.
- Else: OpenClaw documentation.

## Pushup Manager
Build/test locally, deploy to `pm.kendawson.cloud`, fix tooling before app if deploy fails.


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
