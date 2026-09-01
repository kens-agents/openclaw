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

## Promoted From Short-Term Memory (2026-08-31)

<!-- openclaw-memory-promotion:memory:memory/2026-08-25.md:12:14 -->
- **Weather Scraping Block (2026-08-31)**: Wunderground implemented server-side bot detection that blocks `urllib` requests from the server IP. All 10-day forecast crons and heartbeat checks are DISABLED. Parsing logic is still valid on local HTML, but live fetching is blocked. Do not attempt to refresh.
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

## Promoted From Short-Term Memory (2026-09-01)

<!-- openclaw-memory-promotion:memory:memory/2026-08-26.md:13:13 -->
- Morning (Telegram @kendawson session, 07:35–08:09 EDT): Wrote `~/Agents/openclaw-nextcloud/future-features.md` (5,507 bytes) capturing the full analysis: timeline, current CLI fields, available VTODO fields (STATUS, PERCENT-COMPLETE, COMPLETED), implementation approach using existing `_updateProperty` helper, and next steps. [score=0.812 recalls=0 avg=0.620 source=memory/2026-08-26.md:13-13]
<!-- openclaw-memory-promotion:memory:memory/2026-08-26.md:16:16 -->
- Dreaming Check (13:27 EDT): Ken asked if dreaming ran last night. Verified via `openclaw memory status --deep` and DREAMS.md: [score=0.812 recalls=0 avg=0.620 source=memory/2026-08-26.md:16-16]
<!-- openclaw-memory-promotion:memory:memory/2026-08-26.md:17:20 -->
- Dreaming Check (13:27 EDT): Yes, dreaming ran at 3:00 AM EDT on Aug 26 (and Aug 25).; Diary entries for both dates say "A memory trace surfaced, but details were unavailable in this run."; Deep sleep section shows a recent deep run that repaired recall artifacts and rewrote the recall store.; Schedules confirmed active: light=0 3 * * *, deep=0 3 * * * (America/New_York). [score=0.812 recalls=0 avg=0.620 source=memory/2026-08-26.md:17-20]
<!-- openclaw-memory-promotion:memory:memory/2026-08-26.md:23:23 -->
- Model Switch Note (13:30 EDT): Ken noted he just switched models (this session continued on modelstudio/qwen3.8-27b). [score=0.812 recalls=0 avg=0.620 source=memory/2026-08-26.md:23-23]
<!-- openclaw-memory-promotion:memory:memory/2026-08-26.md:5:8 -->
- Morning (Telegram @kendawson session, 07:35–08:09 EDT): Cron check from previous night looked good.; Confirmed 10-day forecast JSON updated; weather condition-log.jsonl is actively building (emoji dataset).; Nextcloud tasks:; Reviewed "To Do List" calendar (8 pending tasks). [score=0.812 recalls=0 avg=0.620 source=memory/2026-08-26.md:5-8]
<!-- openclaw-memory-promotion:memory:memory/2026-08-26.md:9:12 -->
- Morning (Telegram @kendawson session, 07:35–08:09 EDT): Marked "clean car" done via `tasks complete`.; Updated FreeTV server task description (~80% complete, still active) via `tasks edit`.; Found skill can READ but not SET arbitrary STATUS / PERCENT-COMPLETE values. Ken set IN-PROCESS + 79% via the Android app; skill read those back fine.; Created IDEA-019 (via idea-manager): contribute `--status` and `--percent-complete` options to the openclaw-nextcloud skill (`@keithvassallomt`). Plan: make code changes, test locally, then open PR on the dev's GitHub repo — if approved, he pushes to ClawHub. Deferred for now. [score=0.812 recalls=0 avg=0.620 source=memory/2026-08-26.md:9-12]
