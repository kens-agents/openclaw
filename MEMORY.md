# MEMORY.md — Long-Term Rules
Durable facts & standing rules (not a diary). See `TOOLS.md`, `AGENTS.md`, `USER.md`.

## Primary Task — Ken's Active Topic Takes Priority
When Ken is actively discussing or working on a topic with the agent, that topic is the **Primary task**. Heartbeat, error-triage, and background maintenance tasks are deferred until the current conversation with Ken has reached a natural conclusion. Do not interrupt an active discussion with autonomous checks or proactive proposals.

## Self-Improvement Hook — ACTIVE
Installed at `~/.openclaw/hooks/self-improvement/` and wired in `openclaw.json` (fires on bootstrap/reset). Active; verify hook dir + config.

## Memory Search
Local embedding model (no API key). Rebuild with `openclaw memory status --index --agent main` or `openclaw memory index --force`. See `docs/memory/memory-search.md`.

## Gateway Runtime — Never Restart
Only humans can start/stop/restart gateway. Agent edits config; Ken validates/restarts (see AGENTS.md Red Lines)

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

## Promoted From Short-Term Memory (2026-08-16)

<!-- openclaw-memory-promotion:memory:memory/2026-08-10-0903.md:13:16 -->
- What the audit fixed: **README.md** §5/§6: Hostinger skill added to the table; dead paths replaced with the consolidated `skills/hostinger/` location. ✅ Cron-committed at 08:05.; **scripts/README.md**: 4 stale hostinger rows removed; added an "Also see" bullet mirroring the weather precedent. ✅; **AGENTS.md**: Dropped a duplicated Python-toolchain section (-987 B) and tightened the email guardrail + pointer (-1,486 B) — you wanted the directive concise with details offloaded. ✅; **docs/email-setup.md**: Now holds the full sender-verification protocol, blocklist, flow, and `memory/.dreams` reference. ✅ [score=0.812 recalls=0 avg=0.620 source=memory/2026-08-10-0903.md:13-16]
<!-- openclaw-memory-promotion:memory:memory/2026-08-10-0903.md:17:17 -->
- What the audit fixed: **IDEAS.md**: Marked [IDEA-024] as `deprecated` — that "reorganize Hostinger scripts" idea was literally resolved by yesterday's consolidation. ✅ [score=0.812 recalls=0 avg=0.620 source=memory/2026-08-10-0903.md:17-17]
<!-- openclaw-memory-promotion:memory:memory/2026-08-10-0903.md:20:23 -->
- Final budgets (all within hard caps): | File | Size | Target | Cap | |------|------|--------|-----| | AGENTS.md | 9,006 | ≤10,000 | 20,000 ✅ | | TOOLS.md | 6,946 | ≤7,000 | 20,000 ✅ | [score=0.812 recalls=0 avg=0.620 source=memory/2026-08-10-0903.md:20-23]
<!-- openclaw-memory-promotion:memory:memory/2026-08-10-0903.md:24:25 -->
- Final budgets (all within hard caps): | MEMORY.md | 4,046 | ≤3,500 | 20,000 • | | Total injected | 29,050 | ≤30,000 | 60,000 ✅ | [score=0.812 recalls=0 avg=0.620 source=memory/2026-08-10-0903.md:24-25]
<!-- openclaw-memory-promotion:memory:memory/2026-08-10.md:4:7 -->
- Cron Health Monitoring: Configured `failureAlert` on all 6 cron jobs to notify via Telegram after 1 consecutive failure; Cooldowns aligned with job schedules: 2h for bi-hourly jobs, 12h for tri-daily, 24h for daily; Added `poolside/laguna-s-2.1:free` as primary model fallback for all cron jobs (before `inclusionai/ling-2.6-flash`); Verified: `check-email-inbox`, `bi-hourly-github-backup`, `memory-promote-scan`, `Memory Dreaming Promotion`, `weather-cache-update-first-run`, `weather-cache-update-second-run` [score=0.812 recalls=0 avg=0.620 source=memory/2026-08-10.md:4-7]
<!-- openclaw-memory-promotion:memory:memory/2026-08-10.md:10:13 -->
- OpenClaw Retry System Discovery: **Layer 1**: Transient errors (rate limit, overload, network) retry up to 3 times with exponential backoff within a single run; **Layer 2**: Model failover — configured fallbacks tried sequentially within a run; **Layer 3**: Between-scheduled-run backoff — 30s → 1m → 5m → 15m → 60m on consecutive failures; Overload failures trigger up to 10 retries with 2.5s→30s exponential backoff within a turn [score=0.812 recalls=0 avg=0.620 source=memory/2026-08-10.md:10-13]
<!-- openclaw-memory-promotion:memory:memory/2026-08-10.md:16:19 -->
- IDEA Manager Skill (💡): Built structured CLI tool for managing IDEAS.md with validation and atomic writes; Supports both CLI flags and JSON input (`--json` or `--json @file.json`); Prevents format drift and enforces consistent conventions; Commands: `read`, `write`, `edit`, `status` [score=0.812 recalls=0 avg=0.620 source=memory/2026-08-10.md:16-19]
<!-- openclaw-memory-promotion:memory:memory/2026-08-10.md:20:21 -->
- IDEA Manager Skill (💡): Installed as OpenClaw skill at `workspace/skills/idea-manager/`; Git repo: `~/Agents/idea-manager/` [score=0.812 recalls=0 avg=0.620 source=memory/2026-08-10.md:20-21]
<!-- openclaw-memory-promotion:memory:memory/2026-08-10.md:24:26 -->
- Error Triage Completed: `.learnings/ERRORS.md`: 2 resolved, 3 false positives deleted, 1 preserved; Added LRN-20260810-001 documenting sweep false-positive patterns; Added LRN-20260810-002 documenting cron failureAlert + retry system [score=0.812 recalls=0 avg=0.620 source=memory/2026-08-10.md:24-26]
<!-- openclaw-memory-promotion:memory:memory/2026-08-10.md:29:31 -->
- Tooling Updates: Documented `jq` in TOOLS.md for JSON processing; Python formatting toolchain (black, ruff, libcst) in place for workspace; All cron jobs now resilient to model provider failures [score=0.812 recalls=0 avg=0.620 source=memory/2026-08-10.md:29-31]
