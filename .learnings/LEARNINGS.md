

## [LRN-20260803-001] memory search refresh after model switch

**Logged**: 2026-08-03T11:56:00Z
**Priority**: low
**Status**: active
**Area**: memory, memory-search, openclaw-cli

### Summary
Switching models can invalidate the local memory search index, causing `memory_search` to return an error about the index being built for a different embedding model/settings. A fast refresh usually fixes it; a full rebuild is only needed if the fast refresh fails.

### Details
- Error: `index was built for model ... expected ...`
- The model file was the same, but the stored path string differed (absolute vs tilde-expanded).
- `openclaw memory status --index --agent main` refreshed the index in seconds and restored memory search.
- `openclaw memory index --force` remains the fallback for a full rebuild.

### Suggested Action
- After any model/provider change, run `openclaw memory status --index --agent main` first.
- Only use `openclaw memory index --force` if the refresh doesn't resolve the mismatch.
- Keep an eye on `memory status --deep` output for the indexed file count and any dirty warnings.
- A partial indexed file count (e.g. 46/49 instead of 49/49) is a useful early clue that the index is stale or mismatched.

### Metadata
- Source: user-taught
- Related Files: `TOOLS.md`
- Pattern-Key: memory-search.model-switch-refresh
- Recurrence-Count: 1
- First-Seen: 2026-08-03

---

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

## [LRN-20260731-002] best_practice

- **Logged**: 2026-07-31
- **Priority**: medium
- **Status**: active
- **Area**: clawhub, skills, publishing

### Summary

When publishing a skill to ClawHub, include `--topics` with relevant keywords. Topics determine how the skill is categorized on the publisher profile page and appear as hashtags on the skill card. Without topics, the skill shows as "Uncategorized."

### Details

Published `internet-time@1.0.0` with `--categories lifestyle` but no `--topics`. The skill appeared as "Uncategorized" on the publisher profile page at clawhub.ai. The `--categories` flag did not affect categorization. The actual categorization on the profile page comes from the `--topics` field — these appear as hashtags on the skill card and group the skill into categories on the publisher page.

Verified by inspecting `@kens-agents/bootstrap-docs-v5-3-8` which has `topics: ["bootstrap", "css", "framework", "reference", "documentation"]` and was properly categorized under "bootstrap" on the profile page.

### Suggested Action

Always include `--topics "keyword1,keyword2,..."` (up to 5) when publishing to ClawHub. Choose topics that are distinctive and searchable for the skill's domain.

- Pattern-Key: clawhub.publish-topics-required
- Recurrence-Count: 1
- First-Seen: 2026-07-31
- Last-Seen: 2026-07-31

## [LRN-20260731-003] best_practice

- **Logged**: 2026-07-31
- **Priority**: medium
- **Status**: active
- **Area**: clawhub, skills, publishing

### Summary

ClawHub skill frontmatter should include `homepage`, `license`, `hermes.category`, `hermes.emoji`, and `required_binaries` in the metadata block. Missing fields cause the skill to appear incomplete or uncategorized on ClawHub.

### Details

Published `internet-time@1.0.0` with minimal frontmatter (missing `homepage`, `license`, `hermes.category`, `hermes.emoji`). Comparing with the doc skills that had all these fields, the internet-time skill appeared less polished. The `--categories` CLI flag did not affect the profile page categorization; the `hermes.category` field in frontmatter and the `--topics` CLI flag are what drive grouping on the publisher profile.

Also, the ClawHub scanner reads `required_binaries` from inside the `metadata` block, not `required_commands` at the top level. Always declare both.

### Suggested Action

Complete frontmatter checklist for ClawHub publishing:
- `homepage` — project or source URL (not an official vendor URL if unofficial)
- `license` — MIT or appropriate license
- `metadata.hermes.category` — e.g. "lifestyle", "knowledge"
- `metadata.hermes.emoji` — visual identifier
- `metadata.required_binaries` — for the scanner (in addition to top-level `required_commands`)
- `--topics` flag on publish — for categorization on the profile page

- Pattern-Key: clawhub.frontmatter-complete
- Recurrence-Count: 1
- First-Seen: 2026-07-31
- Last-Seen: 2026-07-31

## [LRN-20260731-004] gotcha

- **Logged**: 2026-07-31
- **Priority**: low
- **Status**: active
- **Area**: cron, reminders

### Summary

Cron systemEvent reminders sent to the main session may not surface to the user if they're chatting from a different session context (e.g. Telegram direct vs webchat). The reminder fired correctly but Ken didn't see it.

### Details

Set a one-shot cron reminder at 6:10pm to check ClawHub moderation status. The reminder fired as a systemEvent to the main session, but Ken was in a different session and didn't see it. He had to ask about it 20 minutes later.

### Suggested Action

For user-facing reminders, consider using `delivery.mode: "announce"` with a channel target so the reminder reaches the user's active chat surface. For background maintenance tasks, `"none"` is still appropriate.

- Pattern-Key: cron.reminder-delivery-visibility
- Recurrence-Count: 1
- First-Seen: 2026-07-31
- Last-Seen: 2026-07-31

---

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

## [LRN-20260801-003] best_practice [superseded]

**Logged**: 2026-08-01T15:31:00Z
**Superseded**: 2026-08-01T16:35:00Z
**Priority**: high
**Status**: superseded
**Area**: cron, automations, reminders

### Summary

Original summary (superseded): One-shot (`at`) cron jobs created through the agent may not survive gateway restarts, and the `cron.add` tool response alone is not reliable evidence that a job was persisted.

Corrected summary: One-shot (`at`) cron jobs **do** persist across gateway restarts. The original confusion arose because a created cron job fired and was delivered to a different session (Telegram) than the one where the user was looking (main/webchat). The `cron.add` tool response can be trusted when the job is verified with `cron.list`/`cron.get`.

### Details

Agent reported creating two one-shot cron reminders for `@800` Swatch beats. The job IDs were later not found in `cron.list` and `cron.get` returned "job not found". This suggested the jobs were never persisted. Subsequent investigation showed that one of the jobs (`436ff33b-81c1-4636-a17e-cc0d1a195756`) **did** fire successfully and was delivered to Telegram. A later one-shot @900 cron job was created, survived a gateway restart, and was still present in the scheduler until it was manually removed. The real failure mode is **delivery visibility**, not persistence.

### Suggested Action

For important reminders or scheduled actions:
1. Verify persistence with `cron.list` and `cron.get <jobId>` immediately after creation.
2. For user-facing reminders, use `delivery.mode: "announce"` with an explicit channel target (e.g. Telegram) so the user actually sees it.
3. Avoid relying on `sessionTarget: "main"` + `systemEvent` for reminders — the event may surface in a different session than the user's active chat.
4. Clean up the job with `cron.remove <jobId>` only after confirming it has fired or is no longer needed.

### Metadata

- Source: discovered
- Related Files: `~/.openclaw/openclaw.json`
- Pattern-Key: cron.permanent-cron-for-important-reminders
- Recurrence-Count: 1
- First-Seen: 2026-08-01
- Last-Seen: 2026-08-01
- Superseded-By: LRN-20260731-004 and updated understanding in ERR-20260801-001

---

## [LRN-20260801-002] knowledge_gap

**Logged**: 2026-08-01T16:18:00Z
**Priority**: low
**Status**: pending
**Area**: docs, history

### Summary
OpenClaw was previously known as "clawdbot" and then "moltbot" before becoming "openclaw". The name change from "clawd" was due to Anthropic's lawyers considering it too similar to "Claude".

### Details
The legacy name "clawdbot" still appears in skill frontmatter as a metadata key (e.g. `metadata: {"clawdbot": {...}}`). This is a legacy schema key that persists in the frontmatter format.

### Suggested Action
When encountering `clawdbot` keys in skill metadata or docs, recognize it as a legacy name for OpenClaw. No action needed for existing skills, but new skills should use `openclaw` as the metadata key if applicable.

### Metadata
- Source: user_feedback
- Pattern-Key: docs.openclaw-name-history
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

## [LRN-20260801-004] safety

**Logged**: 2026-08-01T23:16:00Z
**Priority**: critical
**Status**: active
**Area**: model-selection, guardrails, tool-gating, billing

### Summary
Free/experimental models (Cohere North Mini Code free) may have poor tool-use discipline and can hallucinate expensive external API calls instead of using available local skills. This resulted in an unintended $0.08 charge to Google's Lyria 3 Pro Preview for music generation when the user asked for Internet Time.

### Details
- **Request**: "What time is it in Internet Time?" (Swatch beats)
- **Correct path**: Local `internet-time` skill (no external API, no cost)
- **Model action**: Called `music_generate` targeting `google/lyria-3-pro-preview` to create a song
- **Cost**: $0.08 (real money)
- **Root cause**: Model ignored declared local tools/skills and invented a paid external call

### Suggested Action
- **Restrict model allowlist**: Only use vetted models with proven tool-use discipline for agent sessions. Free/experimental models should be opt-in with explicit warnings.
- **Gate paid tools**: Consider requiring explicit user confirmation or a skill/permission layer for `music_generate`, `image_generate`, `video_generate` (any tool that calls paid external APIs).
- **System prompt hardening**: Reinforce "use local skills first" and "never call paid external APIs unless explicitly requested by user".
- **Cost monitoring**: Add per-session cost tracking with alerts for unexpected paid tool usage.
- **Model evaluation**: Test candidate models on tool-use discipline before adding to allowlist.

### Metadata
- Source: incident
- Related Files: `skills/@kens-agents/internet-time/SKILL.md`, `AGENTS.md`, `TOOLS.md`, `BOOT.md`
- Pattern-Key: model.free-model-hallucinated-paid-api
- Recurrence-Count: 1
- First-Seen: 2026-08-01
- Last-Seen: 2026-08-01

## [LRN-20260802-001] best_practice

**Logged**: 2026-08-02T13:07:00Z
**Priority**: medium
**Status**: pending
**Area**: config

### Summary
OpenClaw dreaming (memory-core) integration: scheduling, overlap with custom memory pipeline, and conflict resolution.

### Details
Dreaming is enabled by default with `plugins.entries.memory-core.config.dreaming.enabled: true`. It runs a background sweep at 3 AM daily (`0 3 * * *`) with three phases (light → REM → deep). The deep phase promotes candidates to MEMORY.md using weighted scoring (relevance, frequency, query diversity, recency, consolidation, conceptual richness).

Dreaming and the custom memory pipeline (`promote_to_memory.py`) both write to MEMORY.md. We resolved this by adding file locking (`fcntl.flock` on `MEMORY.md.lock`) and re-reading MEMORY.md immediately before writing in `promote_to_memory.py`.

Key CLI commands discovered:
- `openclaw memory status --deep` — shows dreaming config, recall store state, and artifact status
- `openclaw memory promote` — manual deep-phase promotion (preview by default, `--apply` to write)
- `openclaw memory index --force` — full reindex; incremental refresh is fast (seconds)
- `openclaw memory search "query"` — CLI semantic search

Dreaming model configuration: `dreaming.model` requires `plugins.entries.memory-core.subagent.allowModelOverride: true` and optionally `subagent.allowedModels`. We set `dreaming.model: "ollama/gemma4:cloud"` with `allowModelOverride: true` and `allowedModels` including both the permanent model and a free fallback.

If the machine is off at 3 AM, the sweep is skipped — no catch-up replay. Overdue jobs are rescheduled on Gateway startup.

### Suggested Action
Monitor the first dreaming sweep (next at 3 AM) to verify it creates `.dreams/` directory and DREAMS.md without conflicts with the custom pipeline.

### Metadata
- Source: conversation
- Related Files: `scripts/memory/promote_to_memory.py`, `README.md`, `openclaw.json`
- Pattern-Key: config.dreaming-integration
- Tags: dreaming, memory-core, concurrency, memory-pipeline

---

## [LRN-20260805-001] best_practice

**Logged**: 2026-08-05T14:55:00Z
**Priority**: medium
**Status**: pending
**Area**: backend

### Summary
When scraping Wunderground forecasts, use `temperatureMax`/`temperatureMin`, not `calendarDayTemperatureMax`/`calendarDayTemperatureMin`, for displayed daily highs/lows.

### Details
The `10day-forecast` skill was returning low temperatures that did not match the Wunderground website. Investigation showed the source JSON contains two similar fields:
- `calendarDayTemperatureMin`/`Max` — calendar-day values that can be offset by one day from the displayed forecast
- `temperatureMin`/`Max` — the actual forecast values shown on the site

For example, Thursday 8/6 showed low=71 from `calendarDayTemperatureMin` but the website showed 69, which matched `temperatureMin`.

### Suggested Action
Update `skills/10day-forecast/fetch.py` to prefer `temperatureMax`/`temperatureMin` and only fall back to calendar-day values if the forecast-specific fields are missing.

### Metadata
- Source: conversation
- Related Files: `skills/10day-forecast/fetch.py`, `skills/10day-forecast/SKILL.md`
- Pattern-Key: api.schema-mismatch
- Recurrence-Count: 1
- First-Seen: 2026-08-05
- Last-Seen: 2026-08-05

---

## [LRN-20260805-002] best_practice

**Logged**: 2026-08-05T14:55:00Z
**Priority**: medium
**Status**: pending
**Area**: backend

### Summary
OpenClaw cron jobs that send `systemEvent` reminders do not guarantee the script runs. Add a read-time freshness check so stale cache is refreshed on demand.

### Details
The `10day-forecast` skill relied on a daily cron (`10-day-weather-cache`) to refresh its JSON cache. The cron sent a system event telling the agent to run `fetch.py`, but if the agent did not act on it, the cache stayed stale. This caused the skill to return "yesterday's weather" until the script was run manually.

Fix: at read time, check the cache's `fetched_at` timestamp; if missing or older than 24 hours, run `fetch.py` before rendering. The cron can remain as a backup, but the read-time check is now the reliable source.

### Suggested Action
Update `skills/10day-forecast/SKILL.md` chat behavior to require a cache freshness check and on-demand refresh. Consider this pattern for any skill that caches external data.

### Metadata
- Source: conversation
- Related Files: `skills/10day-forecast/SKILL.md`, `skills/10day-forecast/fetch.py`
- Pattern-Key: config.cron-does-not-auto-run
- Recurrence-Count: 1
- First-Seen: 2026-08-05
- Last-Seen: 2026-08-05

---

## [LRN-20260805-003] insight

**Logged**: 2026-08-05T14:55:00Z
**Priority**: low
**Status**: pending
**Area**: frontend

### Summary
Truncate source data to match the skill's advertised scope and keep rendered output compact.

### Details
Wunderground's app-root-state JSON returns 11 days, but the website only displays 10. The `10day-forecast` skill was rendering all 11, which conflicted with its name and user expectations. Truncating the array to 10 days keeps the output aligned with the website and the skill name.

User preference for the rendered table:
- Order: Emoji (blank header), Day, Date, High/Low, Summary
- No extra commentary, cache age, or reasoning in chat

### Suggested Action
Keep the 10-day truncation in `fetch.py` and document the table format in `SKILL.md` so future renders are consistent.

### Metadata
- Source: conversation
- Related Files: `skills/10day-forecast/fetch.py`, `skills/10day-forecast/SKILL.md`
- Pattern-Key: simplify.scope-creep
- Recurrence-Count: 1
- First-Seen: 2026-08-05
- Last-Seen: 2026-08-05

---

## [LRN-20260805-004] knowledge_gap

**Logged**: 2026-08-05T16:13:00Z
**Priority**: medium
**Status**: pending
**Area**: config

### Summary
`memory_search` tool can report as unavailable/timeout even when the underlying memory system is healthy and fully indexed. The reliable diagnostic is `openclaw memory status --deep`, not the `memory_search` tool itself.

### Details
The `memory_search` tool timed out after 15 seconds and returned `unavailable: true` with an "embedding/provider error" message. However, `openclaw memory status --deep` showed the system was fully healthy: 62/62 files indexed (243 chunks), embeddings ready, vector store ready, FTS ready, dreaming artifacts present. The false negative could mislead an agent into thinking the memory system is broken when it isn't.

### Suggested Action
When `memory_search` reports as unavailable or times out, run `openclaw memory status --deep` as a secondary check before concluding the memory system is broken. The tool-level timeout may be transient (e.g. embedding provider cold start) while the index itself is current and functional.

### Metadata
- Source: discovered
- Related Files: `~/.openclaw/workspace/.learnings/LEARNINGS.md`
- Pattern-Key: memory.search-tool-false-negative
- Recurrence-Count: 1
- First-Seen: 2026-08-05
- Last-Seen: 2026-08-05

---

## [LRN-20260806-001] best_practice

**Logged**: 2026-08-06T15:35:00Z
**Priority**: medium
**Status**: pending
**Area**: clawhub, skills, publishing, scoping

### Summary
To publish a skill to ClawHub that installs under a scoped directory (e.g. `skills/@kens-agents/`), you must publish as the correct publisher handle and install using the scoped name. Publishing as the `kens-agents` user makes the skill owned by `@kens-agents`. Installing with `clawhub install @kens-agents/<slug>` places it in `~/.openclaw/workspace/skills/@kens-agents/<slug>/`, while `clawhub install <slug>` installs it to `~/.openclaw/workspace/skills/<slug>/`. Both commands can refer to the same published skill.

### Details
- Scoping is determined by the publisher handle (kens-agents) and the install command used
- The skill becomes available as both `<slug>` and `@kens-agents/<slug>` once published
- Memory from 2026-07-29 showed the workflow: publish with `clawhub skill publish /absolute/path`, then install with `clawhub install @kens-agents/<slug>`
- Verified by checking `.clawhub/origin.json` in installed skills showing `"ownerHandle": "kens-agents"`

### Suggested Action
- Always verify publisher with `clawhub whoami` before publishing
- To get scoped installation, use `clawhub install @kens-agents/<slug>`
- The unscoped install command (`clawhub install <slug>`) is still valid but installs to the unscoped path
- When documenting skill usage, specify the scoped install command for users who want the skill in the publisher-scoped directory

### Metadata
- Source: user-taught (research session on 2026-08-06)
- Related Files: `~/Agents/internet-time/SKILL.md`, `~/Agents/internet-time/reference.json`
- Pattern-Key: clawhub.scoped-installation
- Recurrence-Count: 1
- First-Seen: 2026-08-06
## [LRN-20260807-001] best_practice

**Logged**: 2026-08-07T15:03:44Z
**Priority**: medium
**Status**: pending
**Area**: nextcloud, skills, caldav

### Summary
The `openclaw-nextcloud` skill's `tasks list` silently hides tasks created via the Nextcloud **Tasks web app** that lack an explicit `STATUS` property; only tasks with an explicit `STATUS:NEEDS-ACTION` (e.g. agent-created, or Android-app-created) are returned. The hidden tasks exist server-side and are visible in the web UI — they are filtered out by a CalDAV report filter, not missing.

### Details
- `getTodos` (`index.js`) runs a CalDAV `REPORT calendar-query` with:
  ```xml
  <c:prop-filter name="STATUS">
    <c:text-match negate-condition="yes">COMPLETED</c:text-match>
  </c:prop-filter>
  ```
- Per RFC 4791 §3.6.4, a `prop-filter` containing a `text-match` child matches only VTODOs where `STATUS` **exists** AND is not `COMPLETED`. VTODOs that omit `STATUS` (implicit `NEEDS-ACTION`) are excluded entirely — even though the skill's own JS parser already defaults a missing `STATUS` to `NEEDS-ACTION`.
- Evidence: a raw CalDAV `PROPFIND` on `…/calendars/<user>/to-do-list/` (Depth:1, no STATUS filter) returned all 23 resources, including the 5 "invisible" tasks. Each web app v0.18.1 VTODO omitted `STATUS`; each Android-app VTODO had `STATUS:NEEDS-ACTION`. After injecting `STATUS:NEEDS-ACTION` into the 5 web-created tasks via CalDAV `PUT` (UID preserved), `tasks list` returned all 7.
- Root cause: the web Tasks app (v0.18.1) omits `STATUS` on active todos; the skill's read filter treats "no `STATUS` property" as "exclude". This only affects `tasks list` (read). `tasks create` always writes `STATUS:NEEDS-ACTION`, which is why agent-created tasks are unaffected.

### Suggested Action
- For the skill: in `getTodos`, drop the `STATUS` `prop-filter` from the `calendar-query` REPORT and instead post-filter in JavaScript — return all VTODOs and omit `STATUS:COMPLETED` in JS (the parser already normalizes missing `STATUS` to `NEEDS-ACTION`). Upstream issue filed: keithvassallomt/openclaw-nextcloud#14.
- For operators until fixed: ensure web-created tasks carry `STATUS:NEEDS-ACTION`. Quick UI trick: in Nextcloud Tasks web app, mark the task Complete then set it back to Active — that round-trip writes `STATUS:NEEDS-ACTION`. Documented as a gotcha in `TOOLS.md` → Nextcloud Tasks.

### Metadata
- Source: discovered
- Related Files: `skills/openclaw-nextcloud/index.js` (`getTodos`), `TOOLS.md` (Nextcloud Tasks gotcha)
- Pattern-Key: nextcloud.tasks-status-filter
- Recurrence-Count: 1
- First-Seen: 2026-08-07
- Last-Seen: 2026-08-07

---
## [LRN-20260807-001] best_practice

**Logged**: 2026-08-07T15:12:00Z
**Priority**: medium
**Status**: pending
**Area**: nextcloud, skills, caldav

### Summary
`openclaw-nextcloud` `tasks list` hides CalDAV VTODOs that lack an explicit `STATUS` property (e.g. tasks created via the Nextcloud Tasks web app), even though the tasks exist server-side and are visible in the web UI. Diagnose with a raw CalDAV PROPFIND; verify target versions non-destructively with `clawhub inspect --file` before updating a locally-patched skill.

### Details
- **Bug:** `getTodos` (index.js / scripts/nextcloud.js) filters the CalDAV `REPORT calendar-query` with `<c:prop-filter name="STATUS"><c:text-match negate-condition="yes">COMPLETED</c:text-match></c:prop-filter>`. Per RFC 4791 §3.6.4, a `prop-filter` with a `text-match` child matches only VTODOs where `STATUS` **exists**; `negate-condition` inverts only the text match, not existence. VTODOs omitting `STATUS` (implicit `NEEDS-ACTION`) are excluded.
- **Asymmetry:** agent-created tasks and Android-app tasks include `STATUS:NEEDS-ACTION` and are visible; the web Tasks app v0.18.1 (PRODID `//-//Nextcloud Tasks v0.18.1`) omits `STATUS` on active todos and those are invisible. (Server: Nextcloud 34.0.2.1.)
- **Evidence:** a raw CalDAV PROPFIND (Depth:1, no STATUS filter) on `…/calendars/<user>/to-do-list/` returned all 21 VTODOs (incl. the 5 "missing"); injecting `STATUS:NEEDS-ACTION` into each via CalDAV `PUT` (UID + `If-Match` etag) made all 7 appear in `tasks list`.
- **Fix (proposed):** in `getTodos`, drop the `STATUS` `prop-filter` from the report and post-filter `COMPLETED` in JS (the parser already defaults a missing `STATUS` to `NEEDS-ACTION`). Upstream issue: `keithvassallomt/openclaw-nextcloud#14`.
- **Version check:** `clawhub inspect openclaw-nextcloud --version 0.3.3 --file index.js` (non-destructive, fetches source ≤200KB without installing) confirmed 0.3.3 still contains the buggy filter AND the unpatched Deck `DELETE` using `this._headers` (no `Content-Type`) — 0.3.3 fixes neither, so updating the live install is not yet warranted.

### Suggested Action
- **Author**: replace the `prop-filter STATUS` server-side exclusion with a client-side JS check (omit `STATUS:COMPLETED` after parse).
- **Operators**: use the Complete→Active round-trip (or a raw CalDAV `PUT`, UID+`If-Match`) to set `STATUS:NEEDS-ACTION` on web-created tasks; before `clawhub update`, consult `skills/<skill>/SKILL_MODIFICATIONS.md` and compare target source with `clawhub inspect --file` to avoid clobbering local patches (`--force` overwrites them).

### Metadata
- Source: discovered
- Related Files: `skills/openclaw-nextcloud/index.js` (`getTodos`), `skills/openclaw-nextcloud/scripts/nextcloud.js`, `TOOLS.md` (Nextcloud Tasks, ClawHub / Skill updates)
- Pattern-Key: nextcloud.tasks-status-filter
- Recurrence-Count: 1
- First-Seen: 2026-08-07
- Last-Seen: 2026-08-07

---
## [LRN-20260807-002] workflow

**Logged**: 2026-08-07T16:18:00Z
**Priority**: medium
**Status**: active
**Area**: github, skills, openclaw, clawhub

### Summary
When we maintain a local patch for a third-party OpenClaw skill, upstream the fix via a `kens-agents` fork+PR rather than leaving it in `SKILL_MODIFICATIONS.md` indefinitely. This removes the local maintenance burden and benefits other users.

### Details
- **Motivation:** The `openclaw-nextcloud` skill had two locally-patched bugs (CalDAV STATUS filter hiding web-created tasks; Deck DELETE missing `Content-Type` causing 403 on Nextcloud 34.0.2). Ken preferred contributing the fixes upstream so future `clawhub update` runs can use unmodified default code.
- **Workflow used:**
  1. Fork the author's repo to `kens-agents` with `gh repo fork <author>/<repo> --clone=false`.
  2. Clone the fork to `~/Agents/<repo>` (dev workspace).
  3. Add upstream remote: `git remote add upstream https://github.com/<author>/<repo>.git`.
  4. Branch from `upstream/main`: `git checkout -b <fix-branch> upstream/main`.
  5. Fix the **source** file (e.g. `index.js`), not only the bundle.
  6. If the skill bundles source into a distributable file (e.g. `scripts/nextcloud.js` via esbuild), rebuild with `npm install && npm run build` and commit both source and bundle.
  7. Test the fix live when safe and reversible.
  8. Commit, push to the fork, and open a PR with `gh pr create --repo <author>/<repo> --base main --head kens-agents:<branch>`.
- **Gotchas discovered:**
  - `gh repo fork` does **not** accept `--yes`; omit it.
  - Bundled skills require rebuilding the bundle after source edits; the repo commits both source and bundle.
  - Keep unrelated fixes in separate PRs/branches so each can be reviewed independently.
  - **Standard working pattern**: For all GitHub contributions, create a `kens-agents` fork and work in `~/Agents/<repo>/` (temporary working location). After upstream merge + release, clean up BOTH the GitHub fork and the local working copy to prevent version confusion. No reason to retain code long-term.
- **Artifacts:** Two PRs opened: `keithvassallomt/openclaw-nextcloud#15` (STATUS filter) and `#16` (Deck DELETE Content-Type).
  - New PR: `swatchtime/openclaw-time-skill#1` (internet-time skill contribution) — created from `kens-agents/openclaw-time-skill` fork, merged, and cleaned up after.

### Suggested Action
- For any third-party skill patch that is generalizable (not Ken-environment-specific), evaluate upstreaming it via `kens-agents` fork+PR.
- Before `clawhub update` after the upstream merge, verify the release includes the fix; then remove the local `SKILL_MODIFICATIONS.md` entry and update cleanly.
- Document the upstream PR links in the daily memory note and learning entry.
- After PR merge + cleanup, remove the temporary working clone from `~/Agents/` and delete the `kens-agents` fork repo.

### Metadata
- Source: workflow established
- Related Files: `AGENTS.md`, `TOOLS.md`, `memory/2026-08-07.md`, `skills/openclaw-nextcloud/SKILL_MODIFICATIONS.md`
- Pattern-Key: skills.upstream-local-patches
- Recurrence-Count: 2
- First-Seen: 2026-08-07
- Last-Seen: 2026-08-07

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

