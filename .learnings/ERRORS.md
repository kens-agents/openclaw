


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
