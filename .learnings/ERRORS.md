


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

## [ERR-20260808-001] check_pr_status.py silent failure when all tracked PRs merge

**Logged**: 2026-08-08T11:46:00Z
**Priority**: high
**Status**: resolved
**Area**: monitoring, github, cron

### Summary
`check_pr_status.py` failed to detect that PRs #15 and #16 in `keithvassallomt/openclaw-nextcloud` transitioned from `open` → `closed`/`merged` between 6:30–7:00 AM EDT (Aug 8). The script exited silently with "no current data" instead of reporting the state change.

### Error
```
DEBUG: current={}
DEBUG: no current data
```

### Context
- **Command:** `python3 /home/ken/.openclaw/workspace/scripts/check_pr_status.py`
- **Root cause:** The script fetches PRs via `gh api repos/{REPO}/pulls --paginate --jq '.[] | {number: .number, state: .state}'`. The GitHub REST API returns **only open PRs** by default — no `state=all` parameter was specified. When all tracked PRs become merged/closed, the API returns `[]`, so `current={}`.
- The script treats an empty `current` dict as a fatal error: it prints `"no current data"` and exits **before** comparing against the saved state in `scripts/.state/pr_status.json` (which still held `{"15": "open", "16": "open"}` at the time of the merge).
- **Verification:** I ran `gh api "repos/keithvassallomt/openclaw-nextcloud/pulls?state=all"` which returned all 11 PRs including #15 and #16 as `state: "closed"`. Without `?state=all`, the same call returns `[]`.
- **Saved state location:** The state file is at `scripts/.state/pr_status.json` (not the workspace-root `.state/` directory), because `WORKSPACE = os.path.dirname(os.path.abspath(__file__))` resolves to the `scripts/` folder. This is a minor gotcha but not the primary bug.
- PRs merged at: #15 → Aug 8 10:44 UTC (6:44 AM EDT), #16 → Aug 8 10:58 UTC (6:58 AM EDT).

### Suggested Fix
Add `?state=all` to the `gh api` URL so closed/merged PRs are included in results:
```python
cmd = ['gh', 'api', f'repos/{REPO}/pulls?state=all', '--paginate', '--jq', '.[] | {number: .number, state: .state}']
```
Additionally, the script should distinguish between "API returned empty because no PRs match" (e.g. new repo) vs "API returned empty because all PRs are closed" — in the latter case it should still save the empty state and compare against the previous snapshot, since `state="closed"` for previously-tracked PRs is itself a change worth surfacing.

### Metadata
- Reproducible: yes
- Related Files: `scripts/check_pr_status.py`, `scripts/.state/pr_status.json`
- Pattern-Key: api.github-api-pulls-defaults-to-open
- Recurrence-Count: 1
- First-Seen: 2026-08-08
- Last-Seen: 2026-08-08

### Resolution
- **Resolved**: 2026-08-08T11:56:00Z
- **Commit**: `scripts/check_pr_status.py` fixed — added `?state=all` to `gh api` call, made script generic with `--repo`, `--pr`, `--state-file`, `--debug` CLI flags, and verified it detects the `open → closed` transition. The `check-pr-status-openclaw-nextcloud` heartbeat task in `HEARTBEAT.md` has been removed since the PRs are now merged and monitoring is no longer needed.
- **Notes**: PRs #15 and #16 in `keithvassallomt/openclaw-nextcloud` were both merged (Aug 8 10:44–10:58 UTC) with passing CI ("committed bundle matches index.js"). The fixes (CalDAV STATUS filter, Deck DELETE Content-Type) are now upstream. No local action required — the monitoring heartbeat check was the only consumer of this script for these PRs.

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

---

## [ERR-20260808-002] openclaw-nextcloud tasks edit --status silently ignored

**Logged**: 2026-08-08T12:15:00Z
**Priority**: low
**Status**: resolved
**Area**: nextcloud, tasks, caldav

### Summary
Attempted to mark a Nextcloud task as complete using `tasks edit --uid <uid> --status COMPLETED`. The command returned success but the task remained NEEDS-ACTION on the server — the --status argument was silently dropped by the CLI parser.

### Error
```
Command: node scripts/nextcloud.js tasks edit --uid 89bba5dd-b8c4-40d1-b553-ec2077f26f5f --status COMPLETED
Return: {"status": "success", "data": {"uid": "89bba5dd-...", "status": "updated"}}
Result: Task still showed NEEDS-ACTION in subsequent tasks list query
```

### Context
- The `tasks edit` subcommand parser only recognizes: --uid, --calendar, --title, --due, --priority, --description, --description-file.
- --status is NOT in the recognized options, so `args.indexOf("--status")` returns -1 and updates stays empty `{}`.
- `updateTask(uid, calendar, {})` is called with an empty updates object — a no-op that still returns success.
- Root cause: misunderstanding the command structure. The correct command is `tasks complete --uid <uid>` (a separate subcommand that calls CalDAV.completeTask, which sets STATUS:COMPLETED, COMPLETED date, and PERCENT-COMPLETE:100).
- Verified: tasks complete --uid <uid> returned `{"status": "completed"}` and the task disappeared from tasks list.

### Suggested Fix
- Use `tasks complete --uid <uid>` instead of `tasks edit --uid <uid> --status COMPLETED`.
- Documented in TOOLS.md under "openclaw-nextcloud Tasks — Completing tasks" and LEARNINGS.md as [LRN-20260808-002].

### Metadata
- Reproducible: yes
- Related Files: skills/@keithvassallomt/openclaw-nextcloud/scripts/nextcloud.js, TOOLS.md
- Pattern-Key: shell.cli-arg-silently-ignored
- Recurrence-Count: 1
- First-Seen: 2026-08-08
- Last-Seen: 2026-08-08

### Resolution
- **Resolved**: 2026-08-08T12:25:00Z
- **Notes**: Root cause was a misunderstanding of the CLI command structure, not a bug in the skill. The fix is to use the correct `tasks complete` subcommand. Documented as a tool gotcha in TOOLS.md and a best_practice learning in LEARNINGS.md.

## [ERR-20260809-85X] openclaw_session_sweep

**Logged**: 2026-08-09T12:11:03.404Z
**Priority**: medium
**Status**: pending
**Area**: config

### Summary
Session-end sweep detected 5 possible errors in the previous OpenClaw session.

### Error
```
**Crons (6 jobs):** 5 green, 1 error:
grep: /home/ken/.openclaw/workspace/openclaw.json: No such file or directory
Traceback (most recent call last):
FileNotFoundError: [Errno 2] No such file or directory: '/home/ken/.openclaw/workspace/openclaw.json'
Updated — the first-run job now has `delivery.mode: "none"`. Next run is at 6:30 AM tomorrow. The error was in the delivery step only (the actual fetch script ran fine; it was the Telegram announce th…
```

### Context
- Detected by the self-improvement hook on `/reset` (OpenClaw has no per-tool-call hook, so errors are swept from the session transcript at session end)
- Session key: agent:main:telegram:direct:8563113206
- Session transcript: /home/ken/.openclaw/agents/main/sessions/b59c755e-eb29-4a90-b71c-82915c90a50e.jsonl
- Excerpts are truncated and redacted; check the transcript for full context

### Suggested Fix
Triage this entry: if the error was real and non-obvious, keep it and fill in the fix; otherwise mark it resolved or delete it. Before keeping it, grep for its Pattern-Key(s) and fold recurrences into the existing entry (bump Recurrence-Count) instead of duplicating.

### Metadata
- Source: openclaw-error-sweep
- Reproducible: unknown
- Pattern-Key: runtime.error
- Pattern-Key: fs.no-such-file
- Pattern-Key: runtime.python-exception
- Pattern-Key: runtime.failure

---

## [ERR-20260810-6N1] openclaw_session_sweep

**Logged**: 2026-08-10T00:29:14.157Z
**Priority**: medium
**Status**: pending
**Area**: config

### Summary
Session-end sweep detected 5 possible errors in the previous OpenClaw session.

### Error
```
- **`trigger.script` is CODE-evaluated, NOT a shell command.** No `&&`, pipes, or `cd` in it — throws `SyntaxError`. Use `trigger: null` + `payload.message` instead. See `.learnings/ERRORS.md` ERR-202…
But first — let me confirm the correct way to list tools. Since `openclaw mcp hostinger-api list` failed earlier, let’s try the more robust approach: use the `hostinger-api` tool namespace discovery v…
/bin/bash: line 1: hostinger: command not found
[assistant turn failed before producing content]
hostinger_mail.py: error: unrecognized arguments: --limit 5
```

### Context
- Detected by the self-improvement hook on `/reset` (OpenClaw has no per-tool-call hook, so errors are swept from the session transcript at session end)
- Session key: agent:main:main
- Session transcript: /home/ken/.openclaw/agents/main/sessions/c4bc78bb-7242-4e68-8e83-540f9b479342.jsonl
- Excerpts are truncated and redacted; check the transcript for full context

### Suggested Fix
Triage this entry: if the error was real and non-obvious, keep it and fill in the fix; otherwise mark it resolved or delete it. Before keeping it, grep for its Pattern-Key(s) and fold recurrences into the existing entry (bump Recurrence-Count) instead of duplicating.

### Metadata
- Source: openclaw-error-sweep
- Reproducible: unknown
- Pattern-Key: runtime.syntax-error
- Pattern-Key: runtime.failure
- Pattern-Key: shell.command-not-found
- Pattern-Key: runtime.error

---

## [ERR-20260810-3MD] openclaw_session_sweep

**Logged**: 2026-08-10T02:48:18.017Z
**Priority**: medium
**Status**: pending
**Area**: config

### Summary
Session-end sweep detected 5 possible errors in the previous OpenClaw session.

### Error
```
"summary": "⚠️ 🛠️ Exec failed: `python3 ~/.openclaw/workspace/scripts/check_email.py`",
"message": "⚠️ 🛠️ Exec failed: `python3 ~/.openclaw/workspace/scripts/check_email.py`"
I have the run history. Let me pull the actual transcript from the failed run's session to see exactly what went wrong.
The failed run's session transcript is empty — the agent errored out before recording anything. The diagnostics only show the generic "Agent couldn't generate a response." Let me check the Ollama side…
Interesting — `gemma4:cloud` shows up as the model used by the run, but `ollama list` is empty locally (Ollama auto-unloads idle models). The prior run even mentioned "initial timeout." Let me dig int…
```

### Context
- Detected by the self-improvement hook on `/new` (OpenClaw has no per-tool-call hook, so errors are swept from the session transcript at session end)
- Session key: agent:main:telegram:direct:8563113206
- Session transcript: /home/ken/.openclaw/agents/main/sessions/d2e9c3c6-d900-4895-9822-27594a735e3b.jsonl
- Excerpts are truncated and redacted; check the transcript for full context

### Suggested Fix
Triage this entry: if the error was real and non-obvious, keep it and fill in the fix; otherwise mark it resolved or delete it. Before keeping it, grep for its Pattern-Key(s) and fold recurrences into the existing entry (bump Recurrence-Count) instead of duplicating.

### Metadata
- Source: openclaw-error-sweep
- Reproducible: unknown
- Pattern-Key: runtime.failure

---

## [ERR-20260810-5A1] openclaw_session_sweep

**Logged**: 2026-08-10T02:48:57.753Z
**Priority**: medium
**Status**: pending
**Area**: config

### Summary
Session-end sweep detected 1 possible error in the previous OpenClaw session.

### Error
```
"description": "Lists active and recently completed asynchronous processes for an Agency Plan website.\n\nEach process has a unique ID (for tracking), a type, and a status (running, completed, failed)…
```

### Context
- Detected by the self-improvement hook on `/reset` (OpenClaw has no per-tool-call hook, so errors are swept from the session transcript at session end)
- Session key: agent:main:main
- Session transcript: /home/ken/.openclaw/agents/main/sessions/03a830c4-0599-4003-93b9-e9c93c9f6672.jsonl
- Excerpts are truncated and redacted; check the transcript for full context

### Suggested Fix
Triage this entry: if the error was real and non-obvious, keep it and fill in the fix; otherwise mark it resolved or delete it. Before keeping it, grep for its Pattern-Key(s) and fold recurrences into the existing entry (bump Recurrence-Count) instead of duplicating.

### Metadata
- Source: openclaw-error-sweep
- Reproducible: unknown
- Pattern-Key: runtime.failure

---
