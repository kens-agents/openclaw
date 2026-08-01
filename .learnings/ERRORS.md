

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
**Priority**: high
**Status**: pending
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

### Suggested Fix
- Before publishing package migrations, check `database/migrations/` for existing versions of the same table.
- After publishing, run migrations and remove any duplicate if a conflict occurs.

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
**Priority**: high
**Status**: pending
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

### Suggested Fix
- Always register custom Fortify action contracts explicitly in a service provider.
- Verify production-specific container bindings by testing on a fresh environment before considering deployment complete.

### Metadata
- Reproducible: yes
- Related Files: `~/Agents/pmserve/app/Providers/AppServiceProvider.php`
- Pattern-Key: laravel.fortify-binding-missing
- Recurrence-Count: 1
- First-Seen: 2026-07-31
- Last-Seen: 2026-07-31
