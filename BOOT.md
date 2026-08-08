# BOOT.md — Session Startup Procedure

**Follow this on every new session or cold start before doing user work.**

## Step 1: Read workspace root docs

These are your standing rules and environment knowledge. Read them even if they were injected as context — re-reading ensures you internalize them:

- `AGENTS.md` — workspace policy and procedures
- `SOUL.md` — persona, tone, closing phrases
- `USER.md` — who you're helping, their working style
- `TOOLS.md` — environment gotchas, tool configurations, safety rules
- `MEMORY.md` — long-term verified facts and standing rules
- `IDENTITY.md` — who you are (name, emoji, vibe)

## Step 2: Read workspace docs folder

- `docs/deck-methodology.md`
- `docs/hostinger-api.md`

(Add any new files that appear here as you discover them.)

## Step 3: Read your skills

At minimum, scan each skill's description to know what's available:

- `skills/10day-forecast/SKILL.md` — extended weather forecasts
- `skills/clawddocs/SKILL.md` — OpenClaw documentation navigation
- `skills/deck-date-sync/SKILL.md` — sync GitHub dates to Nextcloud Deck
- `skills/github/SKILL.md` — GitHub CLI operations
- `skills/github-agent-workflow/SKILL.md` — fork+PR workflow
- `skills/@keithvassallomt/openclaw-nextcloud/SKILL.md` — Nextcloud (Notes, Tasks, Calendar, Files, Deck)
- `skills/self-improving-agent/SKILL.md` — learnings and error tracking
- `skills/workspace-context-audit/SKILL.md` — periodic audit of workspace files against best practices
- `skills/weather/SKILL.md` — current weather forecasts

Only read the full SKILL.md when a task matches that skill — the scan is enough for awareness.

## Step 4: Read recent memory and learnings

- Today's daily note: `memory/YYYY-MM-DD.md` (use current date)
- Yesterday's daily note (if it exists)
- `.learnings/LEARNINGS.md` — lessons and corrections
- `.learnings/ERRORS.md` — known failure patterns
- `.learnings/FEATURE_REQUESTS.md` — wanted capabilities

## Step 5: Check current state

Quick checks before starting work:
- Any active cron jobs that may need attention? (use `cron list`)
- Any recent errors or failures in cron runs?
- Is the weather cache fresh? (check `skills/10day-forecast/10-day-weather.json` modification time — if >24h stale, run `fetch.py`)

## After startup

You're now ready. Proceed with the user's request, or if this was a heartbeat/startup with no user message, respond `HEARTBEAT_OK` if nothing needs attention.
