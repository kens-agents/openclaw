# MEMORY.md — Long-Term Rules
Durable facts & standing rules (not a diary). See `TOOLS.md`, `AGENTS.md`, `USER.md`.

## Primary Task — Ken's Active Topic Takes Priority
When Ken is actively discussing or working on a topic with the agent, that topic is the **Primary task**. Heartbeat, error-triage, cron jobs, and background maintenance tasks are deferred until the current conversation with Ken has reached a natural conclusion. Do not interrupt an active discussion with autonomous checks.

## Self-Improvement Hook — ACTIVE
Installed at `~/.openclaw/hooks/self-improvement/` and wired in `openclaw.json` (fires on bootstrap/reset). Active; verify hook dir + config.

## Memory Search
Local embedding model (no API key). Update with `openclaw memory status --index --agent main`. See `docs/memory/memory-search.md`.

## Gateway Runtime — Never Restart
Only humans can stop/restart gateway. When gateway stops, so do you. Agent can edit config but Ken validates/restarts (see AGENTS.md Red Lines)

## Status Check Preference
When Ken asks for status checks (cron, memory, weather, etc.), always provide current/live data instead of citing historical figures from memory or old sessions.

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
- Never attempt to publish to Clawhub without explicit permission from Ken
- Always use `--dry-run` flag first before [publishing](https://docs.openclaw.ai/clawhub/publishing/)

## Documentation Search Precedence
- General docs: `clawddocs` skill and `search-openclaw` skill.
- Cloudflare queries only: Cloudflare MCP server.
- Else: OpenClaw documentation: https://docs.openclaw.ai

