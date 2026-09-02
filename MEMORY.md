# MEMORY.md — Long-Term Rules
Durable facts & standing rules (not a diary). See `## Tools` section of `AGENTS.md`, `AGENTS.md`, `USER.md`.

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
Publishing rules live in AGENTS.md → ClawHub. Short version: explicit approval required, never publish untested, always `--dry-run` first.

## Documentation Search Precedence
- General docs: `clawddocs` skill and `search-openclaw` skill.
- Cloudflare queries only: Cloudflare MCP server.
- Else: OpenClaw documentation: https://docs.openclaw.ai

## Cron Job Model Configuration
- **Never hardcode `model` or `fallbacks` in cron job payloads.** Cron jobs must inherit `agents.defaults.model` (primary + fallback chain) from `openclaw.json`. Model IDs are fully qualified `provider/company/model` (e.g., `openrouter/poolside/laguna-s-2.1:free`) — unprefixed forms fail with "Unknown model" and silently burn the run's fallback budget. Diagnosed 2026-08-25 after `memory-promote-scan` failures. See `.learnings/LEARNINGS.md` LRN-20260825-002.
- **Watch for regenerators:** jobs managed by `memory-core.short-term-promotion` may regenerate hardcoded overrides on next regeneration.

## Models / Global Config
- Global primary: `openrouter/poolside/laguna-s-2.1:free`
- Fallback chain (15 models): nemotron-super → nemotron-ultra → qwen3-coder-30b → qwen3-next-80b → qwen3.5-27b → stealth/ox-alpha → solar-pro4 → glm-5.2:free → gemma-4-26b-a4b → gemma-4-31b-it → gemma4:cloud → gpt-oss:120b-cloud → ling-3.0-flash → kimi-k2.7-code → glm-5.2
- Order: cheapest/most-capable first → most-expensive last; paid models hit only after free ones exhaust.

## What Belongs in MEMORY.md
MEMORY.md should contain only durable facts and standing rules—not time-bound observations or daily activity.

- **Keep**: Standing rules, verified facts, boundary conditions, red lines
- **Move to `docs/` or `## Tools` section of `AGENTS.md`**: How-tos, configuration details, tool-specific gotchas
- **Move to daily notes**: Time-bound observations, one-off events
- **Remove entirely**: Superseded rules, duplicate entries, diary-style observations

Daily observations belong in `memory/YYYY-MM-DD.md` and are accessible via memory search when needed.
