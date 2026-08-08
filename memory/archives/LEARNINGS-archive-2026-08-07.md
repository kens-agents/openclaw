# Archive for LEARNINGS.md — 2026-08-07

## [LRN-20260731-001] deployment

**Logged**: 2026-07-31T02:45:00Z
**Priority**: high
**Status**: promoted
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

### Promotion
- **Promoted**: MEMORY.md
- **Promoted At**: 2026-08-08T01:02:40.749404+00:00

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
**Status**: promoted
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

### Promotion
- **Promoted**: MEMORY.md
- **Promoted At**: 2026-08-08T01:02:40.749833+00:00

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
**Status**: promoted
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

### Promotion
- **Promoted**: MEMORY.md
- **Promoted At**: 2026-08-08T01:02:40.750035+00:00

### Metadata
- Source: discovered
- Related Files: `~/Agents/pmserve/routes/web.php`
- Pattern-Key: laravel.spa-same-origin-routing
- Recurrence-Count: 1
- First-Seen: 2026-07-31
- Last-Seen: 2026-07-31
## [LRN-20260801-001] knowledge_gap

**Logged**: 2026-08-01T16:09:00Z
**Priority**: medium
**Status**: resolved
**Area**: config, skills

### Summary
Workspace skills can be explicitly disabled in `openclaw.json` under `skills.entries.<skill-name>.enabled = false`. A disabled skill won't appear in the model's available skills list even if all requirements are met.

### Details
The `deck-date-sync` skill was installed locally in the workspace skills directory but showed as "disabled" in `openclaw skills list` and `openclaw skills info`. All requirements (gh, node, pass, env vars) were satisfied. The skill was not visible to the model and not available as a command.

Investigation revealed that `openclaw.json` had an explicit `"deck-date-sync": { "enabled": false }` entry under `skills.entries`. This was likely set during an initial curator run or manual config. Flipping `enabled` to `true` immediately made the skill ready.

The `openclaw skills install --force` command did NOT override this setting — the config entry takes precedence.

### Resolution
- **Resolved**: 2026-08-01T16:12:00Z
- **Notes**: Changed `skills.entries.deck-date-sync.enabled` from `false` to `true` in `openclaw.json`. Skill immediately showed ✓ Ready.

### Suggested Action
When a workspace skill shows as disabled despite all requirements being met, check `openclaw.json` → `skills.entries` for an explicit `enabled: false` entry. The `install --force` command does not override it.

### Metadata
- Source: discovered
- Related Files: `~/.openclaw/openclaw.json`, `~/.openclaw/workspace/skills/deck-date-sync/SKILL.md`
- Pattern-Key: config.skill-explicitly-disabled
- Recurrence-Count: 1
- First-Seen: 2026-08-01
- Last-Seen: 2026-08-01

---
## [LRN-20260801-005] best_practice

**Logged**: 2026-08-01T23:40:00Z
**Priority**: high
**Status**: resolved
**Area**: config, tools, safety

### Summary
Added tool policy denial for paid external API tools (`music_generate`, `image_generate`, `video_generate`) in `openclaw.json` and added corresponding Tool Use Rules to `AGENTS.md`. This provides both hard enforcement (config) and behavioral guidance (prompt) to prevent models from hallucinating paid external API calls.

### Details
- **Incident**: Cohere North Mini Code (free) model ignored local `internet-time` skill and called `music_generate` targeting Google Lyria 3 Pro Preview, incurring $0.08 charge.
- **Config fix**: Added `tools.deny: ["music_generate", "image_generate", "video_generate"]` in `openclaw.json` while keeping `profile: "coding"` (preserves file/OS access).
- **Prompt fix**: Added "Tool Use Rules — Safety" section at top of `AGENTS.md` with:
  1. Use local skills first
  2. Never call paid external APIs unless explicitly requested
  3. Don't invent external API calls when local tools suffice
- **Model action**: Blocked Cohere North Mini Code, Lyria 3 Pro Preview, and Lyria 3 Clip Preview at provider level.

### Resolution
- **Resolved**: 2026-08-01T23:40:00Z
- **Config verified**: Gateway hot-reload applied; tools blocked at policy layer.
- **AGENTS.md updated**: Rules injected into system prompt on next session/turn.

### Suggested Action
- Monitor for any tool policy violations in future sessions.
- Consider `tools.byProvider` restrictions for free models if more free models are added.
- Keep AGENTS.md Tool Use Rules current as model capabilities evolve.

### Metadata
- Source: incident
- Related Files: `~/.openclaw/openclaw.json`, `~/.openclaw/workspace/AGENTS.md`, `.learnings/ERRORS.md` (ERR-20260801-002)
- Pattern-Key: config.paid-tools-denied
- Recurrence-Count: 1
- First-Seen: 2026-08-01
- Last-Seen: 2026-08-01

---
## [LRN-20260807-003] workflow

**Logged**: 2026-08-07T15:41:00Z
**Priority**: medium
**Status**: resolved
**Area**: github, skills, openclaw, clawhub

### Summary
The complete workflow for contributing a skill to a GitHub organization repo: fork to `kens-agents`, work in `~/Agents/<repo>/`, commit, push to fork, open PR, get merged, then clean up both the local working directory and the GitHub fork.

### Details
- **Scenario:** Contributing the internet-time (Swatch beats) skill to `swatchtime/openclaw-time-skill` so it can serve as the official ClawHub source.
- **Initial mistake:** Cloned the repo directly to `~/Agents/internet-time` instead of creating a fork to `kens-agents` first.
- **Correction:** Followed the `github-agent-workflow` skill rules:
  1. Created fork of `swatchtime/openclaw-time-skill` to `kens-agents/openclaw-time-skill` using `gh repo fork swatchtime/openclaw-time-skill --clone=false`.
  2. Set up a feature branch off the fork's main.
  3. Committed changes and pushed to `kens-agents/openclaw-time-skill:feat/openclaw-time-skill`.
  4. Opened a PR from `kens-agents:feat/openclaw-time-skill` → `swatchtime:main` using `gh pr create`.
  5. After Ken reviewed and merged: deleted the local working clone `~/Agents/openclaw-time-skill` and removed the `kens-agents/openclaw-time-skill` GitHub fork.
- **Key distinction:** The OpenClaw workspace installation (`~/.openclaw/workspace/skills/internet-time/`) is a ClawHub-published consumer copy — it is NOT a git clone and should not be manually deleted. Cleanup of working clones and forks is separate from the skill installation.
- **PAT permissions note:** The GitHub PATs used with `gh` CLI are primarily **read-only** (sufficient for reading repos, checking permissions, and opening PRs). Pushing to upstream repos requires fork+PR workflow since direct write access is not available. I do have write access to my own `kens-agents` account for pushing to forks.

### Suggested Action
- After a PR is merged, clean up both the local working directory (`~/Agents/<repo>`) and the GitHub fork (`kens-agents/<repo>`) to avoid confusion with future work.
- Remember that workspace skill installations (`~/.openclaw/workspace/skills/<skill>/`) should only be managed via `clawhub install`/`clawhub uninstall`, never through manual file deletion.

### Metadata
- Source: workflow executed
- Related Files: `AGENTS.md`, `TOOLS.md`, `memory/2026-08-07.md`, `skills/github-agent-workflow/SKILL.md`
- Pattern-Key: github.contribution-workflow-complete
- Recurrence-Count: 1
- First-Seen: 2026-08-07
- Last-Seen: 2026-08-07

---
