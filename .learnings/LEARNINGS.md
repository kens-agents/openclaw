

## [LRN-20260731-001] deployment

**Logged**: 2026-07-31T02:45:00Z
**Priority**: high
**Status**: pending
**Area**: deployment, laravel, hostinger

### Summary
On Hostinger shared hosting, the default `/usr/bin/php` may be PHP 8.3 while the lock file requires PHP 8.4. Always use the explicit PHP 8.4 CLI path for Composer and Artisan.

### Details
During deployment of `pmserve` to Hostinger, `composer install` failed because the default PHP CLI was 8.3.30 and the `composer.lock` required PHP 8.4.x. The fix was to use `/opt/alt/php84/usr/bin/php` together with `/usr/local/bin/composer`.

```bash
/opt/alt/php84/usr/bin/php /usr/local/bin/composer install --no-dev --optimize-autoloader
/opt/alt/php84/usr/bin/php artisan migrate --force
```

### Suggested Action
- On Hostinger, always invoke PHP 8.4 explicitly for Laravel/Composer commands.
- Document the exact PHP CLI path in deployment notes/README.

### Metadata
- Source: discovered
- Related Files: `~/Agents/pmserve/README.md`
- Pattern-Key: hostinger.php84-cli-path
- Recurrence-Count: 1
- First-Seen: 2026-07-31
- Last-Seen: 2026-07-31

---

## [LRN-20260731-002] laravel

**Logged**: 2026-07-31T02:45:00Z
**Priority**: high
**Status**: pending
**Area**: laravel, fortify, dependency-injection

### Summary
Custom Fortify actions must be explicitly bound in a service provider. Publishing the stub class is not enough; the container contract needs a concrete binding.

### Details
The project created `App\Actions\Fortify\CreateNewUser` that implements `Laravel\Fortify\Contracts\CreatesNewUsers` and returns a 409 response for duplicate emails. In production, registration failed with "Target [Laravel\Fortify\Contracts\CreatesNewUsers] is not instantiable." The fix was to bind the implementation in `AppServiceProvider::register()`:

```php
use App\Actions\Fortify\CreateNewUser;
use Laravel\Fortify\Contracts\CreatesNewUsers;

$this->app->singleton(CreatesNewUsers::class, CreateNewUser::class);
```

### Suggested Action
- When overriding Fortify actions, always bind the contract to the concrete implementation in a service provider.
- Keep the binding in `AppServiceProvider` if no separate `FortifyServiceProvider` is used.

### Metadata
- Source: discovered
- Related Files: `~/Agents/pmserve/app/Providers/AppServiceProvider.php`
- Pattern-Key: laravel.fortify-action-binding
- Recurrence-Count: 1
- First-Seen: 2026-07-31
- Last-Seen: 2026-07-31

---

## [LRN-20260731-003] deployment

**Logged**: 2026-07-31T02:45:00Z
**Priority**: high
**Status**: pending
**Area**: deployment, routing, spa, apache

### Summary
For same-origin Laravel + SPA deployments, route all unmatched GET requests to the SPA's `index.html` while leaving Laravel API/auth routes intact.

### Details
On Hostinger, the web root is `public_html/`, and Laravel's `public/` directory sits inside it. We added a root `.htaccess` that routes requests into `public/index.php` and serves static assets from `public/`. Inside `routes/web.php`, a catch-all GET route returns the Preact `index.html` so client-side routing works on refresh/deep-link:

```php
Route::get('/{any?}', function () {
    return response(file_get_contents(public_path('index.html')))
        ->header('Content-Type', 'text/html');
})->where('any', '.*');
```

### Suggested Action
- Use a root `.htaccess` on Hostinger to forward requests to `public/index.php`.
- Add a catch-all GET route in Laravel for SPA deep-linking.
- Keep Fortify/Sanctum POST routes unambiguous so they match before the catch-all.

### Metadata
- Source: discovered
- Related Files: `~/Agents/pmserve/routes/web.php`
- Pattern-Key: laravel.spa-same-origin-routing
- Recurrence-Count: 1
- First-Seen: 2026-07-31
- Last-Seen: 2026-07-31
