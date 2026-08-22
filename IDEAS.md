# IDEAS.md

Persistent ideas, proposals, and speculative directions.

Entries here are durable but not necessarily active.



## [IDEA-001] Add delete capability to idea-manager

**Logged**: 2026-08-10T14:53:00Z
**Priority**: medium
**Status**: completed
**Area**: tooling,skills

Add a --delete flag to the idea-manager skill script to allow surgical removal of individual entries from IDEAS.md. This would provide a safe way to remove entries without manually editing the file, maintaining the skill's validation and atomic write guarantees. This would be for ideas that we abandon or decide not to pursue.

---

---

---

## [IDEA-019] Rotate / archive scan-log.jsonl for memory management script

**Status**: pending

- **What:** `scripts/memory/scan-log.jsonl` is append-only (one line per cron run, ~90/month). Add rotation: when it exceeds N lines (or monthly), move current to `scan-log-YYYY-MM.jsonl` and start fresh.
- **Why:** prevents unbounded growth; keeps the run trail readable + greppable.

---

---

---

## [IDEA-018] SOLACE Network (long-term north-star)

**Status**: pending

- **What:** Ken's long-term vision — build his own OS + networking protocol under the SOLACE Network umbrella. Already a card on the Deck `Projects` board (Long Term stack).
- **Why:** stated aspiration; not a task yet.

---

---

---

## [IDEA-017] Potentially extend git auto-deploy to other Hostinger sites

**Status**: pending

- **What:** the `jesusprayer.net` site already auto-deploys from its GitHub repo to Hostinger (git auto-deploy) — no manual FTP/SFTP. Ken noted he *could* wire his other Hostinger-hosted sites the same way but hasn't yet; finds it convenient.
- **Why:** fits Ken's deploy philosophy (GitHub = source of truth, site = deploy target). Auto-deploy makes the flow auditable and removes the manual/out-of-band FTP step (which risks clobbering, per the jp exception logic).

---

---

---

## [IDEA-016] Pushupman / pmserve dashboard, profile, and server-sync features

**Status**: pending

- **What:** define what a new user should see after registration in the pushupman dashboard, plus future capabilities for the pmserve backend.
  - **Dashboard first-run view:** welcome heading / intro text, quick stats placeholder, CTA to start first exercise.
  - **Profile management:** change email, password, and full name from the app or backend.
  - **Server-synced data:** store pushup history/weights/settings on the server instead of localStorage, so data survives device changes.
  - **News / Announcements:** a backend DB table for site-wide messages shown on the dashboard.
- **Why:** moves pushupman from a local-only app to a real account-backed service.

---

---

---

## [IDEA-015] Branding / styling pass for Pushupman

**Status**: pending

- **What:** integrate existing logos into the pushupman app and pmserve backend; define color palette, typography, and component style direction for both projects.
- **Why:** currently both projects use default Bootstrap / Laravel starter styling; a consistent brand identity makes the app feel finished and professional.

---

---

---

## [IDEA-014] Ensure forecast emoji is consistent across all days

**Status**: pending

- **What:** The 10-day forecast sometimes omits emoji for certain days because the upstream source does not provide one. Add a client-side mapping in the skill/fetch to assign a sensible default emoji for missing conditions so every day shows an icon.
- **Why:** Improves readability and visual consistency of the forecast output.

---

---

---

## [IDEA-013] Offload very old memory files to private GitHub repo

**Status**: pending

- **What:** As `workspace/memory/` daily note files accumulate over time, move the oldest ones to a private GitHub repo instead of keeping them all locally. The agent can still access them via `web_fetch` or by cloning/pulling the repo when needed, but they stop consuming local disk.
- **Prerequisite:** Reorganize `memory/` from flat files (`memory/2026-07-29.md`) to a year/month hierarchy (`memory/2026/07/2026-07-29.md`) — like blog archives. This keeps the directory tidy and makes it natural to offload entire year/month folders when the time comes.
- **Why:** Daily notes grow indefinitely. Old ones are rarely needed in real-time but shouldn't be deleted — they're the raw source for `memory_search` and historical reference. A private repo gives durability + searchability without local clutter. Year/month grouping makes browsing and offloading intuitive.
- **Impact:** `promote_scan.py` and `archive_cleanups.py` would need their file-discovery glob updated to walk subdirectories. `memory_search` indexing should still work (OpenClaw indexes `memory/` recursively).

---

---

---

## [IDEA-012] Compare top ClawHub memory management skills

**Status**: pending

- **What:** Inspect the top 5 memory management skills on ClawHub and compare/contrast their approaches with our own pipeline. Candidates from search results:
  1. `memory-manager` (@marmikcfc) — 30,796 downloads
  2. `memory-tiering` (@sarielwang93) — 16,611 downloads
  3. `smart-memory-manager` (@ayalili) — 2,841 downloads
  4. `memory-reme` (@minybear) — ReMe-powered, cross-session + context compression
  5. `memory-pipeline` (@joe-rlo) — 3,675 downloads
- **Why:** We built our own capture → scan → promote → archive pipeline. Other skills may have good patterns we haven't considered (e.g. context compression, tiered storage, validation). Worth learning from before iterating further.

---

---

---

## [IDEA-011] Tooling for Pushupman Deployment

**Status**: pending

- **What:** Build a deployment pipeline for pushing the Pushup Manager stack (pmserve + pushupman) to production at `pm.kendawson.cloud`. Phased approach: local build script (A) → frontend-only mode → git-based deploy (D).
- **Spec:** `~/Agents/pmdocs/Tooling-For-Deployment.md`
- **Deck card:** Pushupman board, Backlog (id 76)

---

---

---

## [IDEA-010] Review front-end offline registration UI/UX

**Status**: pending

- **What:** Audit and redesign the user-facing messaging and chrome for all offline/online registration paths in `pushupman`: new email online, existing email online (409 conflict), new email offline, existing email offline, network/proxy errors, and post-conflict login with data migration. Map each scenario to clear status indicators, actionable next steps, consistent copy, and accessibility concerns (focus management, ARIA live regions).
- **Why:** The current 409 conflict banner is functional but the overall flow has not been reviewed end-to-end. Users need to understand when their signup is pending, when it failed because the account already exists, and what to do next without confusion.

- **What:** Introduce separate `.env.local` / `.env.production` files (or a deployment config) for `pmserve` and `pushupman` so local development and production work without manual edits each deploy. For the backend this means `APP_URL`, `DB_DATABASE`, `SANCTUM_STATEFUL_DOMAINS`, `SESSION_DOMAIN`, and mail settings can switch automatically. For the frontend it means `VITE_API_BASE_URL` and build target are set per environment. Then build tooling (a script or GitHub Action) that deploys from `~/Agents/pmserve` to Hostinger with the right env file, runs `composer install`, `artisan migrate`, and uploads the SPA.
- **Why:** Today we edited `config/cors.php` and relied on manual `.env` uploads and manual `npm run build` + SCP. That is error-prone and requires remembering to revert or re-apply local settings. Environment-specific files plus an automated deploy script would make dev/prod parity reliable and repeatable.

---

---

---

## [IDEA-009] Add skill-card.md to internet-time skill

**Status**: pending

- **What:** The doc skills (bootstrap-docs, preact-docs) include a `skill-card.md` file with a structured description, methodology, and output format. The internet-time skill doesn't have one. Add it for consistency and completeness.
- **Why:** ClawHub may use skill-card.md for display/metadata. The doc skills have it, internet-time should too.
- **Note (2026-08-06):** Still pending. Not addressed in v1.0.6.

---

---

---

## [IDEA-008] IDEAS archive for pruning completed items

**Status**: pending

- **What:** Create `memory/archives/IDEAS-Archive-YYYY-MM-DD.md` for offloading resolved/deprecated ideas from `IDEAS.md`. No automation needed — just a manual copy when the list gets long. Move completed items to the archive file and remove them from the active file.
- **Why:** IDEAS.md will grow over time. Resolved items clutter the active file and slow down lookups. Archiving keeps the active list focused on open ideas while preserving history. We could add this to our idea-manager skill (and script). We might have a new "archive" command which moves old items from the IDEAS.md file and re-indexes the numbers of the remaining items.

---

---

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

---

---

## [IDEA-006] Seamless Node version upgrades

**Status**: pending

- **What:** Make Node version upgrades friction-free so that switching to a newer NVM-managed Node (e.g. `nvm use 24.x.x`) automatically updates all files and dependencies that currently hardcode the version. Today the workspace is pinned to v24.18.0 in three places: the service `ExecStart`/`PATH`, `openclaw.json`'s `tools.exec.pathPrepend`, and the NVM global packages (`clawhub`, `mermaid`, `@mermaid-js/mermaid-cli`). A future solution might use a single source of truth (e.g. a `NODE_VERSION` file and an install script that rewrites all dependent config files, or a wrapper that resolves `node` dynamically).
- **Why:** Upgrading Node currently requires coordinated edits across multiple files and reinstalling globals. That's brittle and easy to forget.

---

---

---

## [IDEA-005] Audit the 10day-forecast skill for potential publishing

**Status**: pending

- **What:** Review and harden the `10day-forecast` skill so it's ready for ClawHub publishing.
  - Do more testing against the live weather data source.
  - Document the cron setup for fetching the JSON forecast cache.
  - Improve output formatting so emojis appear consistently even when the source feed doesn't include them.
  - **Improve formatting for Telegram channel (markdown tables render poorly).**
  - Add a better way to configure location and units (Fahrenheit/Celsius) before publishing.
  - Make output just the weather with no additional commentary, internal reasoning, or extra text.
- **Why:** `10day-forecast` is the only local skill Ken is considering publishing. It needs to work out-of-the-box for strangers with their own locations and preferences.

---

---

---

## [IDEA-004] Document PR monitoring script + reorganize GitHub scripts

**Status**: pending

- **What:** 
  1. Document the `check_pr_status.py` script (now fixed and made generic) in a Tools & Ops manual (e.g., `docs/tools-and-ops.md` or a section in `TOOLS.md`) — including usage examples for monitoring PRs in any repo.
  2. Eventually, reorganize all GitHub-related scripts (`check_pr_status.py`, any future GitHub scripts) under `scripts/github/` for consistency. The Hostinger scripts reorganization (archived IDEA-024) provides a precedent for this kind of grouping.
- **Why:** The PR monitoring script is now generic (CLI args for `--repo`, `--pr`, `--state-file`, `--debug`) but undocumented. As more GitHub automation scripts are added, having them in a logical grouping under `scripts/github/` will improve discoverability and maintenance.

---

---

---

## [IDEA-003] Migrate ruff config to [tool.ruff.lint]

**Status**: pending

- **What:** `ruff` emits a deprecation warning: top-level `[tool.ruff]` settings (`select`, `ignore`, `fixable`, `unfixable`) should move under `[tool.ruff.lint]` (e.g. `[tool.ruff.lint] select = [...]`).
- **Why:** Newer ruff versions require `[tool.ruff.lint]` for these keys; the top-level form still works but warns. Keeping config current avoids future breakage and the noisy warning.
- **Source:** surfaced during check_email.py ruff cleanup (commit `05bd31c`).

---

---

---

## [IDEA-002] Build webhook email notification pipeline for Hostinger Mail

**Status**: completed
**Tags**: hostinger,email,webhook,cloudflare-tunnel,security-gating
**Decision**: Implemented end-to-end: Hostinger Mail API webhook → Cloudflare Tunnel → OpenClaw Gateway native hooks plugin → check_email.py --read with GPG pre-check + authorized-sender verification. Validated with test email from paypal@solace.network (UID 24), correctly flagged as external sender and escalated. Updated openclaw.json to spawn dedicated webhook sessions instead of routing to agent:main:main (which was erasing session history). Cron (check-email-inbox) remains primary/fallback; webhook is optional real-time channel.

- **What:** Real-time webhook delivery pipeline (Hostinger Mail API → Cloudflare Tunnel → OpenClaw Gateway's native `@openclaw/webhooks` plugin → existing `check_email.py` processing) as an **advanced-user alternative** to the current 2-hour cron-based email polling. Instead of the agent polling the Hostinger Mail API on a schedule, Hostinger POSTs new email notifications directly to an HTTPS endpoint exposed via a Cloudflare Tunnel.
- **Why:** Cut notification latency from up to 2 hours down to seconds; reduce API calls and resource usage when no mail is arriving; provide a manual cron fallback if the tunnel is down. Same processing fidelity as the cron system.
- **Goal:** Get a basic working **proof of concept** running **independently from the cron system** — the webhook path should be a parallel/optional channel, not a replacement. Cron stays the default/zero-config path; webhook is offered as an advanced option requiring technical setup (Cloudflare account + Tunnel + DNS CNAME).
- **Plan:** Full implementation plan written in `~/Agents/hostinger/Hostinger-Mail-Webhook-Plan.md` (5-phase strategy: foundation setup → webhook secret config → email/DNS config → Cloudflare tunnel → local receiver config). Includes a workflow diagram and success criteria. Updated to note the OpenClaw Gateway's native webhook plugin eliminates the need for a standalone receiver daemon (only `cloudflared` is the additional process).

---

---

---
