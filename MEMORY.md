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

## Promoted From Short-Term Memory (2026-08-18)

<!-- openclaw-memory-promotion:memory:memory/2026-08-12.md:4:7 -->
- System Status Check: Gateway running normal, 28 sessions tracked; Memory system healthy: 106/106 files indexed (after re-index), dreaming light sweep ran at 3 AM; Tasks audit: 0 issues (190 tracked); Weather cache: refreshed, current [score=0.812 recalls=0 avg=0.620 source=memory/2026-08-12.md:4-7]
<!-- openclaw-memory-promotion:memory:memory/2026-08-12.md:10:12 -->
- Overnight Issues: **check-email-inbox cron**: Intermittent failures from `gemma4:cloud` model (Aug 11 9:37 PM through Aug 12 5:37 AM — 3 failed cycles out of 9 runs). When gemma4 fails to generate a response, the `check_email.py` script may have already executed (marking email as \Seen) but the escalation step never fires.; **Fix applied** at 07:38 EDT: swapped cron primary model to `poolside/laguna-s-2.1:free` with `gemma4:cloud` and `inclusionai/ling-2.6-flash` as fallbacks.... [score=0.812 recalls=0 avg=0.620 source=memory/2026-08-12.md:10-12]
<!-- openclaw-memory-promotion:memory:memory/2026-08-12.md:15:15 -->
- External Email Escalated: Email from `kendaw99@hotmail.com` (hotmail not in authorized whitelist) at 14:25 UTC Aug 11 requesting "current internet time" reply. No action taken per security protocol — content presented to Ken for manual handling. [score=0.812 recalls=0 avg=0.620 source=memory/2026-08-12.md:15-15]
<!-- openclaw-memory-promotion:memory:memory/2026-08-12.md:18:21 -->
- Memory Test Seed — xertz: **Definition**: to eat or drink greedily due to extreme hunger or thirst; **Etymology**: unknown; considered slang and rare; **Grammar**: xertz (third-person singular: xertzes, present participle: xertzing, past: xertzed); **Meaning**: To down all of (a food or drink) with great speed; to chug or scoff down [score=0.812 recalls=0 avg=0.620 source=memory/2026-08-12.md:18-21]
<!-- openclaw-memory-promotion:memory:memory/2026-08-12.md:22:23 -->
- Memory Test Seed — xertz: **Example**: "Every weekend, I have to xertz my breakfast as fast as possible or else I'm late for my swimming lessons."; Ken indicated this word may be queried later as a memory search test: if Ken asks "What does xertz mean, Bert?", memory_search should find this entry and respond with the definition. [score=0.812 recalls=0 avg=0.620 source=memory/2026-08-12.md:22-23]
