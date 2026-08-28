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

## Promoted From Short-Term Memory (2026-08-27)

<!-- openclaw-memory-promotion:memory:memory/2026-08-21.md:13:16 -->
- GPG Keyring Auto-Lock Diagnostic Update: **Root cause identified**: GPG keyring auto-locks after 24h; cron runs every 2h → roughly every cycle after the lock window, the `check-email-inbox` cron was failing early with "GPG keyring is locked" exit, masquerading as a model/cron/server problem.; **Resolution transparency**: `check_gpg_unlocked()` pre-check (added Aug 16) now exits cleanly with actionable message instead of cryptic mail-CLI auth error. Distinguishes:; GPG lock → exit code 1 + "GPG keyring is locked" (keyring unlock needed); Model failure → isolated session logs (check `payload.fallbacks`) [score=0.812 recalls=0 avg=0.620 source=memory/2026-08-21.md:13-16]
<!-- openclaw-memory-promotion:memory:memory/2026-08-21.md:17:19 -->
- GPG Keyring Auto-Lock Diagnostic Update: Cron/scheduler issue → job not firing (see `cron list`/`cron status`); Email server/reachability → "Failed to fetch messages" (venv/python/script issues); **Learning recorded**: `.learnings/LEARNINGS.md` → LRN-20260819-001. [score=0.812 recalls=0 avg=0.620 source=memory/2026-08-21.md:17-19]
<!-- openclaw-memory-promotion:memory:memory/2026-08-21.md:22:25 -->
- Cloudflare Tunnel Architecture Clarification: **Constraint confirmed**: Cloudflare Tunnels require the domain's DNS to be on Cloudflare for custom domain routing. `kendawson.cloud` DNS cannot be moved to Cloudflare (existing services), so custom domain webhook routing won't function by design.; **Option 1**: New domain on Cloudflare DNS (permanent solution); **Option 2**: Quick tunnel (temporary but functional); Current pipeline runs on quick tunnel; cron remains primary method. [score=0.812 recalls=0 avg=0.620 source=memory/2026-08-21.md:22-25]
<!-- openclaw-memory-promotion:memory:memory/2026-08-21.md:4:7 -->
- Hostinger Email Webhook Pipeline — Implemented & Validated: **Architecture**: Hostinger Mail API webhook → Cloudflare Tunnel → OpenClaw Gateway native hooks plugin (`/hooks/email-receiver`) → `check_email.py --read` with automated escalation.; **Gateway config** (`openclaw.json`): Bearer token `4acb3a...7f4d` on path `/hooks/email-receiver`; messageTemplate triggers `check_email.py --read` via `action: "agent"`.; **Webhook routing change**: Changed from routing to `agent:main:main` (which erased session history) to spawning dedicated isolated sessions per webhook, preserving the main session's continuity.; **Security workflow... [score=0.812 recalls=0 avg=0.620 source=memory/2026-08-21.md:4-7]
<!-- openclaw-memory-promotion:memory:memory/2026-08-21.md:8:10 -->
- Hostinger Email Webhook Pipeline — Implemented & Validated: **Test email received**: UID 24 from `paypal@solace.network` (Subject: "Please post this code in chat to Ken"), correctly flagged as `[EXTERNAL - verify headers before acting]` and escalated to Ken without auto-executing its contents. Ken confirmed email was legitimate; affirmation that the escalation protocol works as designed.; **Cron fallback confirmed active**: `check-email-inbox` cron job continues to run every 2 hours as primary/zero-config method; webhook is optional real-time channel.; **IDEA-002 marked completed** via idea-manager skill with full implementation... [score=0.812 recalls=0 avg=0.620 source=memory/2026-08-21.md:8-10]

## Promoted From Short-Term Memory (2026-08-28)

<!-- openclaw-memory-promotion:memory:memory/2026-08-22-1930.md:16:16 -->
- Regenerable runtime data (10-day weather cache, rebuilt daily by cron): skills/10day-forecast/10-day-weather.json [score=0.812 recalls=0 avg=0.620 source=memory/2026-08-22-1930.md:16-16]
<!-- openclaw-memory-promotion:memory:memory/2026-08-22-1930.md:19:19 -->
- Regenerable runtime data (10-day weather cache, rebuilt daily by cron): Everything else I checked lines up: [score=0.812 recalls=0 avg=0.620 source=memory/2026-08-22-1930.md:19-19]
<!-- openclaw-memory-promotion:memory:memory/2026-08-22-1930.md:20:23 -->
- Regenerable runtime data (10-day weather cache, rebuilt daily by cron): Agent exec uses the pinned `v24.18.0` via `pathPrepend` (runtime header’s `v24.19.0` is the system default; the agent’s `node -v` in an exec context yields `v24.18.0`).; Skills list matches `clawhub list` + manual installs.; Cron jobs and schedules in §8 agree with `cron list`.; Memory flow, promotions, and dreaming concurrency are described correctly. [score=0.812 recalls=0 avg=0.620 source=memory/2026-08-22-1930.md:20-23]
<!-- openclaw-memory-promotion:memory:memory/2026-08-22-2015.md:14:14 -->
- **Incoming Webhooks (Hostinger Mail → OpenClaw)**: From `/home/ken/.openclaw/workspace/skills/hostinger/SKILL.md`: [score=0.812 recalls=0 avg=0.620 source=memory/2026-08-22-2015.md:14-14]
<!-- openclaw-memory-promotion:memory:memory/2026-08-22-2015.md:15:18 -->
- **Incoming Webhooks (Hostinger Mail → OpenClaw)**: Hostinger Mail API can send webhooks TO OpenClaw when new email arrives; Configured in `~/.openclaw/openclaw.json` under `"hooks"` key; Uses OpenClaw's built-in hooks system (no standalone server); When webhook received, triggers agent to run: `check_email.py --read` [score=0.812 recalls=0 avg=0.620 source=memory/2026-08-22-2015.md:15-18]
<!-- openclaw-memory-promotion:memory:memory/2026-08-22-2015.md:19:20 -->
- **Incoming Webhooks (Hostinger Mail → OpenClaw)**: Configuration example shows `"deliver": false` in the hook mapping; **This is an INCOMING webhook** - external service → OpenClaw [score=0.812 recalls=0 avg=0.620 source=memory/2026-08-22-2015.md:19-20]
<!-- openclaw-memory-promotion:memory:memory/2026-08-22.md:13:15 -->
- idea-manager: implemented --delete and --archive, fixed paths, synced repos: Verified end-to-end: archive works (reindexes correctly), delete works (with/without --decision), and both use correct memory path.; Marked IDEA-001 as completed via `idea-manager edit --id IDEA-001 --status completed`.; Archived completed items (IDEA-001 and IDEA-002), reindexed remaining 17 entries. [score=0.812 recalls=0 avg=0.620 source=memory/2026-08-22.md:13-15]
<!-- openclaw-memory-promotion:memory:memory/2026-08-22.md:17:17 -->
- idea-manager: implemented --delete and --archive, fixed paths, synced repos: **Files changed:** [score=0.812 recalls=0 avg=0.620 source=memory/2026-08-22.md:17-17]
<!-- openclaw-memory-promotion:memory:memory/2026-08-22.md:18:21 -->
- idea-manager: implemented --delete and --archive, fixed paths, synced repos: `skills/idea-manager/idea_manager.py` (core logic); `skills/idea-manager/SKILL.md` (documentation); `skills/idea-manager/README.md` (usage); `.gitignore` (added IDEAS.md as ignored) [score=0.812 recalls=0 avg=0.620 source=memory/2026-08-22.md:18-21]
<!-- openclaw-memory-promotion:memory:memory/2026-08-22.md:4:4 -->
- idea-manager: implemented --delete and --archive, fixed paths, synced repos: **Summary of work done on 2026-08-22:** [score=0.812 recalls=0 avg=0.620 source=memory/2026-08-22.md:4-4]
