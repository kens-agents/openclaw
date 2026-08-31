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
Publishing rules live in AGENTS.md → ClawHub. Short version: explicit approval required, never publish untested, always `--dry-run` first.

## Documentation Search Precedence
- General docs: `clawddocs` skill and `search-openclaw` skill.
- Cloudflare queries only: Cloudflare MCP server.
- Else: OpenClaw documentation: https://docs.openclaw.ai


## What Belongs in MEMORY.md
MEMORY.md should contain only durable facts and standing rules—not time-bound observations or daily activity.

- **Keep**: Standing rules, verified facts, boundary conditions, red lines
- **Move to `docs/` or `TOOLS.md`**: How-tos, configuration details, tool-specific gotchas
- **Move to daily notes**: Time-bound observations, one-off events
- **Remove entirely**: Superseded rules, duplicate entries, diary-style observations

Daily observations belong in `memory/YYYY-MM-DD.md` and are accessible via memory search when needed.

## Promoted From Short-Term Memory (2026-08-30)

<!-- openclaw-memory-promotion:memory:memory/2026-08-24-2038.md:16:19 -->
- **Top Picks**: **System76 Gazelle Pro (2026)**; **Why**: Designed *for* Linux (Pop!_OS pre-installed), optimized drivers, and excellent community support.; **Specs**: Up to Intel Core i9-14900H, NVIDIA RTX 4070, 64GB RAM, 4TB SSD, 14" OLED display.; **Ideal For**: Developers, gamers, and power users. [score=0.812 recalls=0 avg=0.620 source=memory/2026-08-24-2038.md:16-19]
<!-- openclaw-memory-promotion:memory:memory/2026-08-24-2038.md:21:24 -->
- **Top Picks**: **Framework Laptop 16 (2026)**; **Why**: Modular design (easily upgradeable/repairable), open-source firmware, and Linux-first philosophy.; **Specs**: AMD Ryzen 9 8940HS, Radeon 780M, 32GB RAM, 2TB NVMe, 16" 3K display.; **Ideal For**: Eco-conscious buyers and tinkerers. [score=0.812 recalls=0 avg=0.620 source=memory/2026-08-24-2038.md:21-24]
<!-- openclaw-memory-promotion:memory:memory/2026-08-24-2038.md:26:29 -->
- **Top Picks**: **Dell XPS 13 Developer Edition (2026)**; **Why**: Pre-installed Ubuntu LTS, thin/light design, and excellent battery life.; **Specs**: Intel Core i7-1460P, Iris Xe Graphics, 16GB RAM, 1TB SSD, 13.4" OLED.; **Ideal For**: Students, writers, and casual Linux users. [score=0.812 recalls=0 avg=0.620 source=memory/2026-08-24-2038.md:26-29]
<!-- openclaw-memory-promotion:memory:memory/2026-08-24-2038.md:31:34 -->
- **Top Picks**: **Lenovo ThinkPad T14s Gen 5 (2026)**; **Why**: Rugged build, long-term support, and ThinkPad’s legendary keyboard.; **Specs**: AMD Ryzen 7 PRO 8840U, Radeon 780M, 32GB RAM, 2TB PCIe, 14" IPS.; **Ideal For**: Professionals needing durability and legacy software compatibility. [score=0.812 recalls=0 avg=0.620 source=memory/2026-08-24-2038.md:31-34]
<!-- openclaw-memory-promotion:memory:memory/2026-08-24.md:12:13 -->
- FTV Dark-Shows Audit — POC context (Ken, 11:45 AM): Morning incident: Android Nextcloud text viewer left orphaned WebDAV lock on results.json → HTTP 423 upload failures; fixed by opening/closing file in web Text editor (LRN-20260824-001). Gateway/memory index healthy after morning re-index.; **Production direction (11:49 AM):** future version lives on the server, writes directly to a DB table (no files); final implementation likely PHP + Preact front end. Python script is reference only — copy uploaded to Nextcloud `/Dev/Projects/FTV check/ftv_check.py` as a "what worked / what didn't" starting point. [score=0.812 recalls=0 avg=0.620 source=memory/2026-08-24.md:12-13]
<!-- openclaw-memory-promotion:memory:memory/2026-08-24.md:4:7 -->
- FTV Dark-Shows Audit — POC context (Ken, 11:45 AM): ftv_check.py is an early **POC** for a future feature in Ken's app; this long run is testing endurance.; No ban or rate-limit from Internet Archive so far = good sign for the approach.; **Production plan:** reuse the Python script as prototype basis; Ken will sign up for an IA account + API token to allow more requests/minute.; **Division of labor (11:58 AM):** Ken is using another LLM to rewrite the back end on a DB with publishing capabilities. Bert's role = cleanup effort — ensuring production data is clean for initial import. [score=0.812 recalls=0 avg=0.620 source=memory/2026-08-24.md:4-7]
<!-- openclaw-memory-promotion:memory:memory/2026-08-24.md:8:11 -->
- FTV Dark-Shows Audit — POC context (Ken, 11:45 AM): **Roadmap context (12:16 PM):** This is the first dead-show sweep in 2 years → new DB starts with clean, freshly-verified data. Near-term focus: get the DB-based server up and running. Later: improved end-user viewer/front end, then ideas like the agent blog (IDEA-020).; **IA identifiers (12:00 PM):** Use verbatim, never normalize. IA doesn't normalize identifiers — any user can make up any identifier with no standard format. Same for file names inside items: no standard naming schema, varies per upload.... [score=0.812 recalls=0 avg=0.620 source=memory/2026-08-24.md:8-11]

## Promoted From Short-Term Memory (2026-08-31)

<!-- openclaw-memory-promotion:memory:memory/2026-08-25.md:12:14 -->
- Weather cache: Cache updated to fresh 10-day forecast (Tue 8/25–Thu 9/3) after manual fetch at 10:11 AM.; Earlier 6:30 AM cron hit Wunderground timeout — silent failure (agentTurn status ok despite script failure).; Added retry/backoff to `fetch.py` + escalation instruction to both weather jobs. [score=0.812 recalls=0 avg=0.620 source=memory/2026-08-25.md:12-14]
<!-- openclaw-memory-promotion:memory:memory/2026-08-25.md:17:17 -->
- Telegram escalation test: Throwaway test job: ran fetch.py with dead URL → failed after retries → `sessions_send` routed message to Telegram session. Confirmed routing works. [score=0.812 recalls=0 avg=0.620 source=memory/2026-08-25.md:17-17]
<!-- openclaw-memory-promotion:memory:memory/2026-08-25.md:20:22 -->
- Models/global config: Global primary: `openrouter/poolside/laguna-s-2.1:free`; Fallback chain (15 models): nemotron-super → nemotron-ultra → qwen3-coder-30b → qwen3-next-80b → qwen3.5-27b → stealth/ox-alpha → solar-pro4 → glm-5.2:free → gemma-4-26b-a4b → gemma-4-31b-it → gemma4:cloud → gpt-oss:120b-cloud → ling-3.0-flash → kimi-k2.7-code → glm-5.2; Order: cheapest/most-capable first → most-expensive last; paid models hit only after free ones exhaust. [score=0.812 recalls=0 avg=0.620 source=memory/2026-08-25.md:20-22]
<!-- openclaw-memory-promotion:memory:memory/2026-08-25.md:25:25 -->
- Memory index: Ken re-indexed. 168/168 files, 805 chunks. Embeddings ready. Clean. [score=0.812 recalls=0 avg=0.620 source=memory/2026-08-25.md:25-25]
<!-- openclaw-memory-promotion:memory:memory/2026-08-25.md:4:7 -->
- Crontask model fix — COMPLETED: Diagnosed `memory-promote-scan` failures: per-job hardcoded `model: "poolside/laguna-s-2.1:free"` (missing `openrouter/` prefix → "Unknown model") + dead fallback `inclusionai/ling-2.6-flash`.; Root cause: jobs bypassed the healthy global fallback chain in `openclaw.json`.; Fix: cleared per-job `model`/`fallbacks` on **all** cron jobs so they inherit `agents.defaults.model` from `openclaw.json`. Changes now happen in one place.; Model IDs are `provider/company/model` (e.g. `openrouter/poolside/laguna-s-2.1:free`).... [score=0.812 recalls=0 avg=0.620 source=memory/2026-08-25.md:4-7]
<!-- openclaw-memory-promotion:memory:memory/2026-08-25.md:8:9 -->
- Crontask model fix — COMPLETED: Affected jobs: memory-promote-scan, weather-cache-update (first+second), weather-condition-log (first+second), bi-hourly-github-backup, Memory Dreaming Promotion ([managed-by=memory-core.short-term-promotion] — may regenerate hardcoded overrides on next regeneration; watch).; TOOLS.md updated: documented "don't hardcode cron model/fallbacks" rule. [score=0.812 recalls=0 avg=0.620 source=memory/2026-08-25.md:8-9]
