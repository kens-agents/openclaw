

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

## [ERR-20260731-001] duplicate Sanctum migration

**Logged**: 2026-07-31T02:45:00Z
**Resolved**: 2026-08-06T12:47:00Z
**Priority**: high
**Status**: won't fix
**Area**: laravel, migrations, sanctum

### Summary
Publishing Fortify/Sanctum resources created a duplicate `create_personal_access_tokens_table` migration, causing `php artisan migrate` to fail with "table personal_access_tokens already exists".

### Error
```
SQLSTATE[HY000]: General error: 1 table "personal_access_tokens" already exists
```

### Context
- The project already had a migration from an earlier Sanctum install.
- Running `php artisan migrate --force` after publishing Fortify resources failed because both migrations tried to create the same table.
- Fixed by removing the newer duplicate migration file and keeping the original one.

### Resolution
Marked as won't fix per user request - this is a historical issue that has been resolved in the specific deployment context and does not require ongoing tracking.

### Metadata
- Reproducible: yes
- Related Files: `~/Agents/pmserve/database/migrations/`
- Pattern-Key: laravel.duplicate-sanctum-migration
- Recurrence-Count: 1
- First-Seen: 2026-07-31
- Last-Seen: 2026-07-31

---

## [ERR-20260731-002] Fortify CreatesNewUsers not instantiable

**Logged**: 2026-07-31T02:45:00Z
**Resolved**: 2026-08-06T12:47:00Z
**Priority**: high
**Status**: won't fix
**Area**: laravel, fortify, dependency-injection

### Summary
Registration failed in production with "Target [Laravel\Fortify\Contracts\CreatesNewUsers] is not instantiable" because the custom action was never bound to the container contract.

### Error
```
Illuminate\Contracts\Container\BindingResolutionException:
Target [Laravel\Fortify\Contracts\CreatesNewUsers] is not instantiable
```

### Context
- `App\Actions\Fortify\CreateNewUser` existed locally and implemented the contract.
- The project had no `FortifyServiceProvider` and the contract was not registered in `AppServiceProvider`.
- Local dev may have worked because another provider or auto-discovery registered it; production did not.
- Fixed by binding `CreatesNewUsers::class` to `CreateNewUser::class` in `AppServiceProvider::register()`.

### Resolution
Marked as won't fix per user request - this is a historical issue that has been resolved in the specific deployment context and does not require ongoing tracking.

### Metadata
- Reproducible: yes
- Related Files: `~/Agents/pmserve/app/Providers/AppServiceProvider.php`
- Pattern-Key: laravel.fortify-binding-missing
- Recurrence-Count: 1
- First-Seen: 2026-07-31
- Last-Seen: 2026-07-31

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

## [ERR-20260804-1XV] openclaw_session_sweep

**Logged**: 2026-08-04T15:28:36.832Z
**Resolved**: 2026-08-06T12:36:00Z
**Priority**: medium
**Status**: resolved
**Area**: config

### Summary
Session-end sweep detected 2 possible errors in the previous OpenClaw session.

### Error
```
- Error: `index was built for model ... expected ...`
The project created `App\Actions\Fortify\CreateNewUser` that implements `Laravel\Fortify\Contracts\CreatesNewUsers` and returns a 409 response for duplicate emails. In production, registration failed …
```

### Context
- Detected by the self-improvement hook on `/new` (OpenClaw has no per-tool-call hook, so errors are swept from the session transcript at session end)
- Session key: agent:main:main
- Session transcript: /home/ken/.openclaw/agents/main/sessions/bc9974e3-29ab-4b21-ab45-d80137eb219d.jsonl
- Excerpts are truncated and redacted; check the transcript for full context

### Resolution
Both issues have been addressed:
1. Memory search index/model mismatch: Documented in [LRN-20260803-001] - run `openclaw memory status --index --agent main` to refresh index after model switches
2. Laravel Fortify CreatesNewUsers not instantiable: This is a known issue that was resolved by binding the contract in AppServiceProvider (see [LRN-20260731-002] in LEARNINGS.md)

### Metadata
- Source: openclaw-error-sweep
- Reproducible: unknown
- Pattern-Key: runtime.error
- Pattern-Key: runtime.failure

---

## [ERR-20260804-1FH] openclaw_session_sweep

**Logged**: 2026-08-04T21:32:26.620Z
**Resolved**: 2026-08-06T12:36:00Z
**Priority**: medium
**Status**: resolved
**Area**: config

### Summary
Session-end sweep detected 5 possible errors in the previous OpenClaw session.

### Error
```
Got it. Since the GPG key is now unlocked, I can retry that Nextcloud operation that failed earlier if you'd like.
"thinking": "Ken says he unlocked the GPG key. This is in response to a failed exec earlier where GPG was cancelled. I should acknowledge and maybe check if the nextcloud operation or whatever needs r…
"text": "Got it. Since the GPG key is now unlocked, I can retry that Nextcloud operation that failed earlier if you'd like.\n\nWant me to re-run `node ~/.openclaw/workspace/skills/openclaw-nextcloud/s…
Wait, let me reconsider. The user said "I unlocked the GPG key" which suggests there was a previous failed operation. But the session history might have been truncated. I need to find the actual comma…
The memory search shows recent nextcloud activity but not a specific failed command in the last few minutes. I need to be honest with Ken that I don't see the command in my current visible session his…
```

### Context
- Detected by the self-improvement hook on `/new` (OpenClaw has no per-tool-call hook, so errors are swept from the session transcript at session end)
- Session key: agent:main:telegram:direct:8563113206
- Session transcript: /home/ken/.openclaw/agents/main/sessions/ceb109d3-afb4-4ae5-b08f-473f5b2d7b24.jsonl
- Excerpts are truncated and redacted; check the transcript for full context

### Resolution
This entry appears to be related to a GPG key unlocking issue that was resolved in conversation. The user indicated they had unlocked the GPG key, which would resolve the underlying cause of any GPG-related failures. The Nextcloud operation retry offer was made in context of the unlocked key.

### Metadata
- Source: openclaw-error-sweep
- Reproducible: unknown
- Pattern-Key: runtime.failure

---

## [ERR-20260805-001] fs.no-such-file — get_swatch_time.py wrong path

**Logged**: 2026-08-05T21:40:00Z
**Priority**: low
**Status**: pending
**Area**: config

### Summary
User tried to run `python3 ~/.openclaw/workspace/scripts/get_swatch_time.py` and got "No such file or directory". The script is actually located inside the internet-time skill directory at `~/.openclaw/workspace/skills/@kens-agents/internet-time/scripts/get_swatch_time.py`.

### Error
```
python3: can't open file '/home/ken/.openclaw/workspace/scripts/get_swatch_time.py': [Errno 2] No such file or directory
```

### Context
- User expected the script to be at `~/scripts/` but it lives inside the skill directory.
- The `scripts/` directory at workspace root contains backup, hostinger, memory, and text-formatter utilities — no internet-time script.
- The correct path is `~/.openclaw/workspace/skills/@kens-agents/internet-time/scripts/get_swatch_time.py`.

### Resolution
This issue has been diagnosed and is already being tracked in IDEAS.md for a future fix in the internet-time skill. The fix will be implemented in a future update of the skill.

### Metadata
- Reproducible: yes
- Related Files: `~/.openclaw/workspace/skills/@kens-agents/internet-time/SKILL.md`
- Pattern-Key: fs.no-such-file
- Recurrence-Count: 1
- First-Seen: 2026-08-05
- Last-Seen: 2026-08-05
