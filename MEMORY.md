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
