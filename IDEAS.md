# IDEAS.md

Persistent ideas, proposals, and speculative directions.

Entries here are durable but not necessarily active.



## [IDEA-019] Contribute new feature to openclaw-nextcloud skill -- ability to set extra metadata for nextcloud tasks (e.g. status and percentage complete)

**Logged**: 2026-08-26T07:55:39Z

---

## [IDEA-018] Add grouping to the Idea list. Example: be able to group similar IDs together via tags. Tag might be 'Pushupman' and all IDs could be sorted under that tag.

**Logged**: 2026-08-24T21:52:01Z
**Priority**: medium
**Status**: pending
**Area**: idea-manager,productivity,tagging
**Source**: User request

Enhance idea-manager to support grouping ideas by tags (e.g., tag='Pushupman') to enable filtering, sorting, and clustered display of related ideas. This improves organization and discoverability of thematic clusters within the idea list.

---

## [IDEA-001] Amazon Affiliate marketing component - contextual product ads

**Logged**: 2026-08-24T13:14:25Z
**Priority**: medium
**Status**: pending
**Area**: ftv,monetization,affiliate
**Source**: Ken brainstorm 2026-08-24 during FTV audit
**Tags**: affiliate,amazon,ads,monetization,contextual

Replace current 3rd-party ad manager (random casino/crypto ads) with content-matched Amazon affiliate links. TWO SURFACES: (1) blog posts/show pages - 'Get the poster!' / 'Get the complete DVD boxed set!' links, small text ads with thumbnail; (2) IN-APP NAVBAR while watching - app knows what show the user is watching; navbar subtly rotates relevant products during playback, unobtrusive, links open new tab. DESIGN: per-show product mappings (keywords/ASINs) in DB; agent auto-suggests products per title for approval. CAVEATS: PA-API 5.0 needs qualifying sales (reports say 3 or 10 in trailing 30 days - Amazon changed rules ~late 2025, verify at signup); FTC disclosure required; PA-API TOS limits price/image caching (~24h). Fallback v1: plain affiliate links without PA-API.

---

## [IDEA-002] Agent-generated blog content for FTV site

**Logged**: 2026-08-24T12:10:46Z
**Priority**: medium
**Status**: pending
**Area**: ftv,content,seo
**Source**: Ken brainstorm 2026-08-24 during FTV audit
**Tags**: seo,blog,automation,agent-content

[Name: 'Laraly' - CONFIRMED AVAILABLE 2026-08-24 (web + GitHub clear). Ken will probably use it.] Simple news/info blog for FTV site, agent-freshened. Mission: locate/surface/highlight hidden gems in IA. Posts: nostalgia/trivia/indexable listings ('New show added', etc). Stack: Laravel, DB source of truth, PUBLISH = export to flat files (HTMLy-style static serving). Auth: Fortify + Socialite OAuth. Comments V2 (registered users, moderated; nostalgia UGC boosts SEO). Agent integration: ship AGENTS.md / llms.txt docs with the platform teaching agents conventions - file placement, formatting, desired tone - so content generation 'runs itself'. Future: agent cross-posts blog content to social media. Laravel Boost MCP gives agent access; publish step gates generated content. Open source + contributors. Prototype: htmly.com. Difficulty ~4/10 core.

---

## [IDEA-003] Improve 10-day weather forecast for ClawHub publication

**Logged**: 2026-08-23T21:33:33Z
**Priority**: high
**Status**: pending
**Area**: clawhub,weather,skills
**Source**: Mini-spec discussion 2026-08-23
**Decision**: Mini-spec created at skills/10day-forecast/new-work-mini-spec.md. Three-script model, template-based output, first-run config, 2-week emoji data collection.

Transform the current location-hardcoded weather skill into a generic, publishable ClawHub skill.

ARCHITECTURE:
- fetch.py: Unchanged — fetches weather, caches to 10-day-weather.json
- output.py: New — reads JSON, applies emoji mapping, formats via templates
- log_conditions.py: New (temporary) — logs conditions for 2-week emoji data gathering

FIRST-RUN SETUP:
- settings.json stores location + units
- Mandatory agent prompts on first run (location, units)
- Chicago/F defaults as fallback only

OUTPUT FORMAT:
- Template-based: templates/markdown_layout.txt (web/desktop) + templates/mobile_layout.txt (Telegram)
- Simple {PLACEHOLDER} replacement, no heavy templating engine
- Inline emojis, no labeled columns, no tables
- Missing values: leave blank (no dashes)

EMOJI MAPPING:
- Phase 1: 2-week data collection via log_conditions.py → condition-log.jsonl
- Phase 2: Build CONDITION_EMOJI_MAP from real data
- Phase 3: Delete log_conditions.py and cron jobs

DATA FORMAT:
- Clean up source field (remove fetch method details)
- Keep ISO 8601 fetched_at
- US-only for V1 (international deferred)

CRON:
- No default cron for skill usage
- On-demand invocation
- Existing fetch cron kept separate

FILES:
Create: output.py, log_conditions.py, settings.json, templates/markdown_layout.txt, templates/mobile_layout.txt
Update: SKILL.md

---

## [IDEA-017] Rotate / archive scan-log.jsonl for memory management script

**Status**: pending

- **What:** `scripts/memory/scan-log.jsonl` is append-only (one line per cron run, ~90/month). Add rotation: when it exceeds N lines (or monthly), move current to `scan-log-YYYY-MM.jsonl` and start fresh.
- **Why:** prevents unbounded growth; keeps the run trail readable + greppable.

---

## [IDEA-016] SOLACE Network (long-term north-star)

**Status**: pending

- **What:** Ken's long-term vision — build his own OS + networking protocol under the SOLACE Network umbrella. Already a card on the Deck `Projects` board (Long Term stack).
- **Why:** stated aspiration; not a task yet.

---

## [IDEA-015] Potentially extend git auto-deploy to other Hostinger sites

**Status**: pending

- **What:** the `jesusprayer.net` site already auto-deploys from its GitHub repo to Hostinger (git auto-deploy) — no manual FTP/SFTP. Ken noted he *could* wire his other Hostinger-hosted sites the same way but hasn't yet; finds it convenient.
- **Why:** fits Ken's deploy philosophy (GitHub = source of truth, site = deploy target). Auto-deploy makes the flow auditable and removes the manual/out-of-band FTP step (which risks clobbering, per the jp exception logic).

---

## [IDEA-014] Pushupman / pmserve dashboard, profile, and server-sync features

**Status**: pending

- **What:** define what a new user should see after registration in the pushupman dashboard, plus future capabilities for the pmserve backend.
  - **Dashboard first-run view:** welcome heading / intro text, quick stats placeholder, CTA to start first exercise.
  - **Profile management:** change email, password, and full name from the app or backend.
  - **Server-synced data:** store pushup history/weights/settings on the server instead of localStorage, so data survives device changes.
  - **News / Announcements:** a backend DB table for site-wide messages shown on the dashboard.
- **Why:** moves pushupman from a local-only app to a real account-backed service.

---

## [IDEA-013] Branding / styling pass for Pushupman

**Status**: pending

- **What:** integrate existing logos into the pushupman app and pmserve backend; define color palette, typography, and component style direction for both projects.
- **Why:** currently both projects use default Bootstrap / Laravel starter styling; a consistent brand identity makes the app feel finished and professional.

---

## [IDEA-012] Offload very old memory files to private GitHub repo

**Status**: pending

- **What:** As `workspace/memory/` daily note files accumulate over time, move the oldest ones to a private GitHub repo instead of keeping them all locally. The agent can still access them via `web_fetch` or by cloning/pulling the repo when needed, but they stop consuming local disk.
- **Prerequisite:** Reorganize `memory/` from flat files (`memory/2026-07-29.md`) to a year/month hierarchy (`memory/2026/07/2026-07-29.md`) — like blog archives. This keeps the directory tidy and makes it natural to offload entire year/month folders when the time comes.
- **Why:** Daily notes grow indefinitely. Old ones are rarely needed in real-time but shouldn't be deleted — they're the raw source for `memory_search` and historical reference. A private repo gives durability + searchability without local clutter. Year/month grouping makes browsing and offloading intuitive.
- **Impact:** `promote_scan.py` and `archive_cleanups.py` would need their file-discovery glob updated to walk subdirectories. `memory_search` indexing should still work (OpenClaw indexes `memory/` recursively).

---

## [IDEA-011] Compare top ClawHub memory management skills

**Status**: pending

- **What:** Inspect the top 5 memory management skills on ClawHub and compare/contrast their approaches with our own pipeline. Candidates from search results:
  1. `memory-manager` (@marmikcfc) — 30,796 downloads
  2. `memory-tiering` (@sarielwang93) — 16,611 downloads
  3. `smart-memory-manager` (@ayalili) — 2,841 downloads
  4. `memory-reme` (@minybear) — ReMe-powered, cross-session + context compression
  5. `memory-pipeline` (@joe-rlo) — 3,675 downloads
- **Why:** We built our own capture → scan → promote → archive pipeline. Other skills may have good patterns we haven't considered (e.g. context compression, tiered storage, validation). Worth learning from before iterating further.

---

## [IDEA-010] Tooling for Pushupman Deployment

**Status**: pending

- **What:** Build a deployment pipeline for pushing the Pushup Manager stack (pmserve + pushupman) to production at `pm.kendawson.cloud`. Phased approach: local build script (A) → frontend-only mode → git-based deploy (D).
- **Spec:** `~/Agents/pmdocs/Tooling-For-Deployment.md`
- **Deck card:** Pushupman board, Backlog (id 76)

---

## [IDEA-009] Review front-end offline registration UI/UX

**Status**: pending

- **What:** Audit and redesign the user-facing messaging and chrome for all offline/online registration paths in `pushupman`: new email online, existing email online (409 conflict), new email offline, existing email offline, network/proxy errors, and post-conflict login with data migration. Map each scenario to clear status indicators, actionable next steps, consistent copy, and accessibility concerns (focus management, ARIA live regions).
- **Why:** The current 409 conflict banner is functional but the overall flow has not been reviewed end-to-end. Users need to understand when their signup is pending, when it failed because the account already exists, and what to do next without confusion.

- **What:** Introduce separate `.env.local` / `.env.production` files (or a deployment config) for `pmserve` and `pushupman` so local development and production work without manual edits each deploy. For the backend this means `APP_URL`, `DB_DATABASE`, `SANCTUM_STATEFUL_DOMAINS`, `SESSION_DOMAIN`, and mail settings can switch automatically. For the frontend it means `VITE_API_BASE_URL` and build target are set per environment. Then build tooling (a script or GitHub Action) that deploys from `~/Agents/pmserve` to Hostinger with the right env file, runs `composer install`, `artisan migrate`, and uploads the SPA.
- **Why:** Today we edited `config/cors.php` and relied on manual `.env` uploads and manual `npm run build` + SCP. That is error-prone and requires remembering to revert or re-apply local settings. Environment-specific files plus an automated deploy script would make dev/prod parity reliable and repeatable.

---

## [IDEA-008] Add skill-card.md to internet-time skill

**Status**: completed
**Decision**: Completed: skill-card.md added to internet-time skill.

- **What:** The doc skills (bootstrap-docs, preact-docs) include a `skill-card.md` file with a structured description, methodology, and output format. The internet-time skill doesn't have one. Add it for consistency and completeness.
- **Why:** ClawHub may use skill-card.md for display/metadata. The doc skills have it, internet-time should too.
- **Note (2026-08-06):** Still pending. Not addressed in v1.0.6.

---

## [IDEA-007] Voice capability for OpenClaw (STT/TTS)

**Status**: pending

- **What:** Add speech-to-text and text-to-speech to OpenClaw so Ken can talk to Bert and hear responses back. Target platforms: Telegram and Android node. This would require both STT (Ken speaks → text) and TTS (Bert's text → spoken response).
- **Research needed:**
  - Token usage implications for STT/TTS cloud APIs
  - Cloud vs local capabilities (e.g. npm libraries for TTS, Whisper for STT)
  - Gateway integration — how would voice input/output flow through OpenClaw?
  - Telegram bot API voice message support
  - Android node — has microphone and speakers, could be the primary interface
  - This machine has no speakers or microphone — local testing would need the Android device
- **Why:** Hands-free interaction with the agent. More natural on mobile, especially when driving or walking.

---

## [IDEA-006] Seamless Node version upgrades

**Status**: pending

- **What:** Make Node version upgrades friction-free so that switching to a newer NVM-managed Node (e.g. `nvm use 24.x.x`) automatically updates all files and dependencies that currently hardcode the version. Today the workspace is pinned to v24.18.0 in three places: the service `ExecStart`/`PATH`, `openclaw.json`'s `tools.exec.pathPrepend`, and the NVM global packages (`clawhub`, `mermaid`, `@mermaid-js/mermaid-cli`). A future solution might use a single source of truth (e.g. a `NODE_VERSION` file and an install script that rewrites all dependent config files, or a wrapper that resolves `node` dynamically).
- **Why:** Upgrading Node currently requires coordinated edits across multiple files and reinstalling globals. That's brittle and easy to forget.

---

## [IDEA-005] Document PR monitoring script + reorganize GitHub scripts

**Status**: pending

- **What:** 
  1. Document the `check_pr_status.py` script (now fixed and made generic) in a Tools & Ops manual (e.g., `docs/tools-and-ops.md` or a section in `TOOLS.md`) — including usage examples for monitoring PRs in any repo.
  2. Eventually, reorganize all GitHub-related scripts (`check_pr_status.py`, any future GitHub scripts) under `scripts/github/` for consistency. The Hostinger scripts reorganization (archived IDEA-024) provides a precedent for this kind of grouping.
- **Why:** The PR monitoring script is now generic (CLI args for `--repo`, `--pr`, `--state-file`, `--debug`) but undocumented. As more GitHub automation scripts are added, having them in a logical grouping under `scripts/github/` will improve discoverability and maintenance.

---

## [IDEA-004] Migrate ruff config to [tool.ruff.lint]

**Status**: pending

- **What:** `ruff` emits a deprecation warning: top-level `[tool.ruff]` settings (`select`, `ignore`, `fixable`, `unfixable`) should move under `[tool.ruff.lint]` (e.g. `[tool.ruff.lint] select = [...]`).
- **Why:** Newer ruff versions require `[tool.ruff.lint]` for these keys; the top-level form still works but warns. Keeping config current avoids future breakage and the noisy warning.
- **Source:** surfaced during check_email.py ruff cleanup (commit `05bd31c`).

---
