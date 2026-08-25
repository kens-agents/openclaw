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


## Promoted From Short-Term Memory (2026-08-24)

<!-- openclaw-memory-promotion:memory:memory/2026-07-29.md:186:209 -->
- Skill publishing requires explicit user approval - File inclusion: ClawHub includes `scripts/*.json` but excludes root-level non-`.md` files during publish - `clawhub skill publish` requires absolute path ## Skill Install → Official ClawHub Swap - Removed manually installed local copies from `~/.openclaw/workspace/skills/` - Installed official ClawHub versions: `clawhub install @kens-agents/bootstrap-docs-v5-3-8` and `clawhub install @kens-agents/preact-docs-v10-29-7` - Installed path includes scope: `~/.openclaw/workspace/skills/@kens-agents/` - Both verified working with real queries against ~/Agents/pushupman/ (Preact +... [score=0.861 recalls=6 avg=0.586 source=memory/2026-07-29.md:186-209]
<!-- openclaw-memory-promotion:memory:memory/2026-07-29.md:172:191 -->
- # Memory - 2026-07-29 (Afternoon Session — Doc Skills Launch) ## Published Skills to ClawHub - Published `bootstrap-docs-v5-3-8@1.0.0` (ID: k978jwtxbt5ks9wq9vaan1xt2s8bfkkm) and `preact-docs-v10-29-7@1.0.0` (ID: k97b25hes5s2qnv09f44bn513h8betpd) to ClawHub - ClawHub publish workflow: `clawhub skill publish /absolute/path` (relative paths fail) - Published skills go through an automated batch process (~hourly) before appearing on the "New" tab - After batching, they show as "Visible" with "Updated 1m ago" — no human moderation required - Confirmed test skills were visible in the "New" tab within hours, despite returning "not found"... [score=0.824 recalls=5 avg=0.622 source=memory/2026-07-29.md:172-191]
<!-- openclaw-memory-promotion:memory:memory/2026-08-18.md:5:8 -->
- Check-email-inbox cron (7:37 AM): Ran `check_email.py --read` as part of the cron job.; **GPG keyring was locked** — script exited early with code 1 and message: "GPG keyring is locked. Email check couldn't proceed."; This is expected behavior: the GPG keyring auto-locks after 24h. The script pre-checks GPG unlock status via `pass show test/secret` before attempting mail access.; No new emails were checked; no actions taken. [score=0.812 recalls=0 avg=0.620 source=memory/2026-08-18.md:5-8]
<!-- openclaw-memory-promotion:memory:memory/2026-08-18.md:9:9 -->
- Check-email-inbox cron (7:37 AM): To proceed, the GPG keyring needs to be unlocked first (Ken handles manually). [score=0.812 recalls=0 avg=0.620 source=memory/2026-08-18.md:9-9]

## Promoted From Short-Term Memory (2026-08-25)

<!-- openclaw-memory-promotion:memory:memory/2026-08-12.md:15:24 -->
- Email from `kendaw99@hotmail.com` (hotmail not in authorized whitelist) at 14:25 UTC Aug 11 requesting "current internet time" reply. No action taken per security protocol — content presented to Ken for manual handling. ### Memory Test Seed — xertz - **Definition**: to eat or drink greedily due to extreme hunger or thirst - **Etymology**: unknown; considered slang and rare - **Grammar**: xertz (third-person singular: xertzes, present participle: xertzing, past: xertzed) - **Meaning**: To down all of (a food or drink) with great speed; to chug or scoff down - **Example**: "Every weekend, I have to xertz my breakfast as fast as... [score=0.862 recalls=4 avg=0.739 source=memory/2026-08-12.md:15-24]
<!-- openclaw-memory-promotion:memory:memory/2026-08-19.md:11:14 -->
- Diagnosis pattern for future check-email failures: | Symptom | Likely cause | |---|---| | Exit code 1, "GPG keyring is locked" | GPG auto-lock after 24h — unlock keyring manually | | Exit code 1, Mail CLI auth error | GPG pre-check not yet added or `pass` not configured | [score=0.814 recalls=0 avg=0.620 source=memory/2026-08-19.md:11-14]
<!-- openclaw-memory-promotion:memory:memory/2026-08-19.md:15:18 -->
- Diagnosis pattern for future check-email failures: | Exit code 0, "No new emails" | Normal — no new unread messages | | Exit code 0, "Failed to fetch messages" | Mail CLI venv/python issue or script missing | | Model error in isolated session logs | Model unavailable — check `payload.fallbacks` | | Cron job not firing at all | Check scheduler status / `cron list` | [score=0.814 recalls=0 avg=0.620 source=memory/2026-08-19.md:15-18]
<!-- openclaw-memory-promotion:memory:memory/2026-08-19.md:20:20 -->
- Diagnosis pattern for future check-email failures: Key insight: the GPG pre-check means the check-email cron can now distinguish "GPG issue" from "model issue" from "server issue" — three failure modes that were previously conflated. [score=0.814 recalls=0 avg=0.620 source=memory/2026-08-19.md:20-20]
<!-- openclaw-memory-promotion:memory:memory/2026-08-19.md:23:26 -->
- Related: `skills/hostinger/scripts/mail/check_email.py` — `check_gpg_unlocked()` function; `memory/2026-08-16.md` — GPG check added; `memory/2026-08-18.md` — First real trigger (7:37 AM cron, exit code 1); `.learnings/LEARNINGS.md` — entry to be added [score=0.814 recalls=0 avg=0.620 source=memory/2026-08-19.md:23-26]
<!-- openclaw-memory-promotion:memory:memory/2026-08-19.md:5:7 -->
- GPG keyring root-cause insight (11:12 AM EDT): User observation after unlocking the GPG keyring: many "check email" failures previously misdiagnosed as model failures (gemma4:cloud), cron-not-running, or email-server-unreachable were actually caused by the **GPG keyring being locked** (auto-locks after 24h).; The `check_gpg_unlocked()` pre-check in `check_email.py` (added Aug 16) now catches this condition cleanly and exits with an actionable message ("GPG keyring is locked.... [score=0.814 recalls=0 avg=0.620 source=memory/2026-08-19.md:5-7]
