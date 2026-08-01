

## [ERR-20260801-001] Cron jobs reported as scheduled but not persisted

**Logged**: 2026-08-01T15:23:00Z
**Priority**: high
**Status**: pending
**Area**: cron, automations, gateway, scheduling

### Summary
Agent reported that two one-time cron reminders (for `@800` Swatch beats) were successfully created with job IDs `29712260-fabe-490f-83e7-ce0cda8c05e8` and `436ff33b-81c1-4636-a17e-cc0d1a195756`. The `cron.add` tool responses appeared successful at the time, but the job IDs were later not found by `cron.get` and did not appear in `cron.list`. Gateway logs show no record of the jobs being created, scheduled, or executed.

### Error
```
cron job not found: 29712260-fabe-490f-83e7-ce0cda8c05e8
cron job not found: 436ff33b-81c1-4636-a17e-cc0d1a195756
```

### Context
- The jobs were intended to fire at `@800` Swatch beats (14:12:00 EST / 18:12:00 UTC).
- User restarted the gateway multiple times after the jobs were supposedly created.
- OpenClaw docs state that automations persist in a shared SQLite database and survive gateway restarts.
- Other cron jobs (GitHub backup, weather cache, memory promote scan) remained intact across restarts.
- The gateway was restarted before the scheduled fire time, so the jobs should still have existed.

### Possible Causes
1. The `cron.add` tool returned a success response but the gateway did not actually persist the jobs.
2. The agent hallucinated or misreported the job creation.
3. The jobs were created in a transient state store that was lost on restart.
4. The jobs were created with invalid parameters but the error was swallowed.

### Suggested Fix / Prevention
- After creating any cron/automation job, immediately verify it with `cron.list` and `cron.get <jobId>`.
- Do not rely on a single success response from `cron.add`; always confirm persistence.
- Check gateway logs for the actual `cron.add` call when jobs seem to disappear.
- For one-time reminders, consider using a recurring cron with a tight trigger condition as a backup, or use an external calendar/ICS event instead of a one-shot automation.

### Metadata
- Reproducible: unknown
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
