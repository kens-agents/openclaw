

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
