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

## Status Check Preference
When Ken asks for status checks (cron, memory, weather, etc.), provide current/live data instead of citing historical figures from memory or previous sessions.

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

---

*Note: Dated observations, time-bound incidents, and test seeds have been moved to `memory/YYYY-MM-DD.md` daily notes (preserved in memory/2026-08-12.md and memory/2026-08-15.md respectively). Tool-specific config notes (GPG keyring auto-lock, cron model fallbacks) have been offloaded to `TOOLS.md`.*

## Promoted From Short-Term Memory (2026-08-22)

<!-- openclaw-memory-promotion:memory:memory/2026-08-16.md:6:9 -->
- GPG keyring unlock check added to check_email.py: **What:** Added `check_gpg_unlocked()` function to `skills/hostinger/scripts/mail/check_email.py`. It runs `pass show test/secret` (10s timeout) before `fetch_recent_unseen()`. If GPG is locked, prints `GPG keyring is locked. Email check couldn't proceed.` to stderr and exits with code 1.; **Why:** The GPG keyring auto-locks after 24h. In a cron context this caused `check_email.py` to fail with a cryptic auth error from the Mail CLI.... [score=0.812 recalls=0 avg=0.620 source=memory/2026-08-16.md:6-9]
<!-- openclaw-memory-promotion:memory:memory/2026-08-16.md:10:11 -->
- GPG keyring unlock check added to check_email.py: **Pattern-Key:** hostinger.gpg-keyring-unlock-check; **Files:** `skills/hostinger/scripts/mail/check_email.py`, `skills/hostinger/SKILL.md`, `skills/hostinger/scripts/mail/README.md`, `TOOLS.md` [score=0.812 recalls=0 avg=0.620 source=memory/2026-08-16.md:10-11]
<!-- openclaw-memory-promotion:memory:memory/2026-08-16.md:14:14 -->
- Workspace context audit: Completed on Telegram (agent:main:telegram session read the webchat session transcript and finished the audit). Do not re-attempt in this session. [score=0.812 recalls=0 avg=0.620 source=memory/2026-08-16.md:14-14]
<!-- openclaw-memory-promotion:memory:memory/2026-08-16.md:17:17 -->
- Memory rule added: Added "Primary Task — Ken's Active Topic Takes Priority" to MEMORY.md: when Ken is actively discussing/working on something, heartbeat and background tasks are deferred until the conversation reaches a natural conclusion. [score=0.812 recalls=0 avg=0.620 source=memory/2026-08-16.md:17-17]
<!-- openclaw-memory-promotion:memory:memory/2026-08-16.md:20:21 -->
- Incident: agent got stuck on workspace-context-audit: Agent got hung up on the workspace-context-audit task around 15:30 EDT. Did not respond to Ken's check-in at 16:04 ("Did you get stuck?"). Ken completed the audit manually via Telegram. When Ken returned to webchat at 15:44, agent resumed the same task instead of recognizing it was done. Gateway + session restarted.; Learning: agent must check in with Ken before re-engaging on tasks that were completed in other sessions. Session isolation means the agent can't see cross-channel completions. [score=0.812 recalls=0 avg=0.620 source=memory/2026-08-16.md:20-21]

## Promoted From Short-Term Memory (2026-08-23)

<!-- openclaw-memory-promotion:memory:memory/2026-08-17.md:14:15 -->
- HEARTBEAT.md update: Added "Priority" section to clarify that heartbeat tasks defer to active work. If Ken is actively discussing/working on a topic, that is the Primary task — do not interrupt with heartbeat checks.; Trimmed from 2,249 to 2,122 chars. [score=0.812 recalls=0 avg=0.620 source=memory/2026-08-17.md:14-15]
<!-- openclaw-memory-promotion:memory:memory/2026-08-17.md:18:19 -->
- TOOLS.md trim: Compressed the `jq` section (removed verbose code example) and the Python Formatting Toolchain section (details offloaded to docs/).; Trimmed from 7,222 to 6,607 chars. [score=0.812 recalls=0 avg=0.620 source=memory/2026-08-17.md:18-19]
<!-- openclaw-memory-promotion:memory:memory/2026-08-17.md:22:23 -->
- README.md corrections: Added missing `idea-manager` skill to the Core skills table.; Updated cron jobs table: corrected job names (`bi-hourly-github-backup`, `weather-cache-update-first-run`/`second-run`), added missing jobs (`check-email-inbox`, `Memory Dreaming Promotion`), updated alert column. [score=0.812 recalls=0 avg=0.620 source=memory/2026-08-17.md:22-23]
<!-- openclaw-memory-promotion:memory:memory/2026-08-17.md:26:26 -->
- Dreaming review policy: **Going forward**: Occasionally review MEMORY.md and clean it up if it grows beyond ~3,500 chars. The dreaming system promotes from daily notes but can include time-bound observations and duplicates — these should be pruned back to durable standing rules only. Operational logs (errors, corrections, one-off events) should go in `.learnings/` rather than `memory/YYYY-MM-DD.md` to avoid promotion into MEMORY.md. Use preview tools (`openclaw memory promote` without `--apply`, `promote-explain`, `rem-harness`) before allowing promotion. [score=0.812 recalls=0 avg=0.620 source=memory/2026-08-17.md:26-26]
<!-- openclaw-memory-promotion:memory:memory/2026-08-17.md:5:5 -->
- Workspace Context Audit: Ran a full workspace-context-audit using the `workspace-context-audit` skill. Key findings and actions: [score=0.812 recalls=0 avg=0.620 source=memory/2026-08-17.md:5-5]
<!-- openclaw-memory-promotion:memory:memory/2026-08-17.md:8:11 -->
- MEMORY.md pruning: **Problem**: MEMORY.md had grown to 8,696 chars (2.5× the 3,500 practical target) due to "Promoted From Short-Term Memory" sections auto-generated by the dreaming system.; **Root cause**: Dreaming was promoting time-bound observations (cron status reports, one-off event logs, audit summaries) and duplicates of rules already in AGENTS.md/TOOLS.md — instead of durable standing rules only.; **Fix**: Removed all promotional sections.... [score=0.812 recalls=0 avg=0.620 source=memory/2026-08-17.md:8-11]
