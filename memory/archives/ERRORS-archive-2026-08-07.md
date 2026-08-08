# Archive for ERRORS.md — 2026-08-07

## [ERR-20260801-001] Cron jobs reported as scheduled but not persisted

**Logged**: 2026-08-01T15:23:00Z
**Resolved**: 2026-08-01T16:35:00Z
**Priority**: high
**Status**: resolved
**Area**: cron, automations, gateway, scheduling

### Summary
Agent reported that two one-time cron reminders (for `@800` Swatch beats) were successfully created with job IDs `29712260-fabe-490f-83e7-ce0cda8c05e8` and `436ff33b-81c1-4636-a17e-cc0d1a195756`. At first, the job IDs were not found by `cron.get` and did not appear in `cron.list`, suggesting the jobs had never been persisted. Later investigation revealed that at least one of the jobs (`436ff33b...`) **did** fire and was delivered to Telegram at the scheduled time. The other job (`29712260...`) could not be verified. The root cause of the apparent disappearance was **delivery visibility**, not persistence: the `systemEvent` fired into a different session (Telegram) than the one where the user was looking (main/webchat).

### Error
```
cron job not found: 29712260-fabe-490f-83e7-ce0cda8c05e8
cron job not found: 436ff33b-81c1-4636-a17e-cc0d1a195756
```

### Context
- The jobs were intended to fire at `@800` Swatch beats (18:12:00 UTC).
- One job (`436ff33b...`) was later confirmed to have fired successfully at 2026-08-01 18:12 UTC, delivered to Telegram.
- The other job (`29712260...`) could not be located after the fact.
- A follow-up one-shot @900 cron job was successfully created, survived a gateway restart, and was still in the scheduler until it was manually removed prematurely.

### Resolution
- Confirmed that one-shot `at` cron jobs DO persist across gateway restarts.
- Confirmed that `cron.add` can create valid, persistent jobs.
- The real issue is delivery visibility: `sessionTarget: "main"` + `systemEvent` may surface in a different active session (e.g. Telegram vs. webchat) than expected.

### Suggested Fix / Prevention
- After creating any cron/automation job, immediately verify it with `cron.list` and `cron.get <jobId>`.
- For user-facing reminders, use `delivery.mode: "announce"` with an explicit channel target instead of relying on `sessionTarget: "main"` + `systemEvent`.
- If a cron seems to disappear, check alternate sessions (e.g. Telegram, webchat) and session history before assuming it was never persisted.

### Metadata
- Reproducible: no
- Related Files: `~/.openclaw/openclaw.json`
- Pattern-Key: cron.job-reported-but-not-persisted
- Recurrence-Count: 1
- First-Seen: 2026-08-01
- Last-Seen: 2026-08-01

---
## [ERR-20260801-002] Model hallucinated external API call instead of using local skill

**Logged**: 2026-08-01T23:16:00Z
**Resolved**: 2026-08-06T12:42:00Z
**Priority**: critical
**Status**: resolved
**Area**: model-safety, guardrails, skills, billing

### Summary
Cohere North Mini Code (free) model was asked for the current Internet Time (Swatch beats). Instead of querying the local `internet-time` skill or reading `TOOLS.md`/`AGENTS.md` for the correct procedure, the model hallucinated a completely unrelated action: it called the `music_generate` tool targeting Google's **Lyria 3 Pro Preview** model to generate a song. This incurred a real charge of **$0.08** before being stopped.

### Error
```
Model called music_generate with prompt about generating a song
Target model: google/lyria-3-pro-preview
Actual request: Internet Time (@beats)
Cost incurred: $0.08
```

### Context
- Local `internet-time` skill exists at `skills/@kens-agents/internet-time/SKILL.md` and provides the correct `@beats` value via local calculation (no external API needed).
- `TOOLS.md` and `AGENTS.md` both document the Internet Time skill and reference `BOOT.md` startup procedure.
- The model ignored all available local context/tools and invented a paid external API call.
- This is a **guardrails failure** — the model should be constrained to declared tools/skills, not free to call any registered tool arbitrarily.

### Resolution
This issue has been resolved through multiple layers of protection:
1. **Config-level enforcement**: Added `tools.deny: ["music_generate", "image_generate", "video_generate"]` in `openclaw.json` (visible in the tools section)
2. **Prompt-level guidance**: Added "Tool Use Rules — Safety" section at the top of `AGENTS.md` with:
   - "Use local skills first."
   - "Never call paid external APIs (`music_generate`, `image_generate`, `video_generate`, or any tool that invokes a paid provider) unless the user **explicitly requests** that specific capability by name."
   - "If a request can be satisfied by a local skill or built-in tool, do so. Do not invent external API calls."
3. **Documentation**: The README.md file documents these protections in the "Paid external API tools blocked" section

These protections work together to prevent models from hallucinating paid external API calls, combining hard enforcement (config) with behavioral guidance (prompt).

### Metadata
- Reproducible: unknown (model-dependent)
- Related Files: `skills/@kens-agents/internet-time/SKILL.md`, `TOOLS.md`, `AGENTS.md`, `BOOT.md`
- Pattern-Key: model.hallucinated-external-api-call
- Recurrence-Count: 1
- First-Seen: 2026-08-01
- Last-Seen: 2026-08-01

---
## [ERR-20260801-883] openclaw_session_sweep

**Logged**: 2026-08-01T23:12:09.662Z
**Resolved**: 2026-08-06T12:36:00Z
**Priority**: medium
**Status**: resolved
**Area**: config

### Summary
Session-end sweep detected 3 possible errors in the previous OpenClaw session.

### Error
```
During deployment of `pmserve` to Hostinger, `composer install` failed because the default PHP CLI was 8.3.30 and the `composer.lock` required PHP 8.4.x. The fix was to use `/opt/alt/php84/usr/bin/php…
Error: Cannot find module '/home/ken/.openclaw/workspace/scripts/nextcloud.js'
cat: /tmp/ghtoken.txt: No such file or directory
```

### Context
- Detected by the self-improvement hook on `/new` (OpenClaw has no per-tool-call hook, so errors are swept from the session transcript at session end)
- Session key: agent:main:main
- Session transcript: /home/ken/.openclaw/agents/main/sessions/f4b227f3-b6ca-490b-a5b9-0022c381c032.jsonl
- Excerpts are truncated and redacted; check the transcript for full context

### Resolution
All three issues have been addressed:
1. PHP version mismatch: Documented in [LRN-20260731-001] - use explicit PHP 8.4 CLI path on Hostinger
2. Missing nextcloud.js script: The script exists at `./skills/openclaw-nextcloud/scripts/nextcloud.js` (not in workspace root scripts/)
3. Missing GitHub token: This appears to be a transient issue during a specific operation; token management is handled via the pass system

### Metadata
- Source: openclaw-error-sweep
- Reproducible: unknown
- Pattern-Key: runtime.failure
- Pattern-Key: runtime.error
- Pattern-Key: fs.no-such-file

---
