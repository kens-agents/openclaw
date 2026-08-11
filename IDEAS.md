# IDEAS.md

Persistent ideas, proposals, and speculative directions.

Entries here are durable but not necessarily active.



## [IDEA-036] Add archiving capability to idea-manager

**Logged**: 2026-08-10T14:53:00Z
**Priority**: medium
**Status**: pending
**Area**: tooling,skills

Add a --delete flag to the idea-manager skill script to allow removal of entries from IDEAS.md. This would provide a safe way to remove entries without manually editing the file, maintaining the skill's validation and atomic write guarantees.

---

## [IDEA-027] Build webhook email notification pipeline for Hostinger Mail

**Status**: pending

- **What:** Real-time webhook delivery pipeline (Hostinger Mail API → Cloudflare Tunnel → OpenClaw Gateway's native `@openclaw/webhooks` plugin → existing `check_email.py` processing) as an **advanced-user alternative** to the current 2-hour cron-based email polling. Instead of the agent polling the Hostinger Mail API on a schedule, Hostinger POSTs new email notifications directly to an HTTPS endpoint exposed via a Cloudflare Tunnel.
- **Why:** Cut notification latency from up to 2 hours down to seconds; reduce API calls and resource usage when no mail is arriving; provide a manual cron fallback if the tunnel is down. Same processing fidelity as the cron system.
- **Goal:** Get a basic working **proof of concept** running **independently from the cron system** — the webhook path should be a parallel/optional channel, not a replacement. Cron stays the default/zero-config path; webhook is offered as an advanced option requiring technical setup (Cloudflare account + Tunnel + DNS CNAME).
- **Plan:** Full implementation plan written in `~/Agents/hostinger/Hostinger-Mail-Webhook-Plan.md` (5-phase strategy: foundation setup → webhook secret config → email/DNS config → Cloudflare tunnel → local receiver config). Includes a workflow diagram and success criteria. Updated to note the OpenClaw Gateway's native webhook plugin eliminates the need for a standalone receiver daemon (only `cloudflared` is the additional process).

---

## [IDEA-026] Migrate ruff config to [tool.ruff.lint]

**Status**: pending

- **What:** `ruff` emits a deprecation warning: top-level `[tool.ruff]` settings (`select`, `ignore`, `fixable`, `unfixable`) should move under `[tool.ruff.lint]` (e.g. `[tool.ruff.lint] select = [...]`).
- **Why:** Newer ruff versions require `[tool.ruff.lint]` for these keys; the top-level form still works but warns. Keeping config current avoids future breakage and the noisy warning.
- **Source:** surfaced during check_email.py ruff cleanup (commit `05bd31c`).

---

## [IDEA-025] Document PR monitoring script + reorganize GitHub scripts

**Status**: pending

- **What:** 
  1. Document the `check_pr_status.py` script (now fixed and made generic) in a Tools & Ops manual (e.g., `docs/tools-and-ops.md` or a section in `TOOLS.md`) — including usage examples for monitoring PRs in any repo.
  2. Eventually, reorganize all GitHub-related scripts (`check_pr_status.py`, any future GitHub scripts) under `scripts/github/` for consistency. The Hostinger scripts reorganization (IDEA-024) provides a precedent for this kind of grouping.
- **Why:** The PR monitoring script is now generic (CLI args for `--repo`, `--pr`, `--state-file`, `--debug`) but undocumented. As more GitHub automation scripts are added, having them in a logical grouping under `scripts/github/` will improve discoverability and maintenance.

---

## [IDEA-024] Organize Hostinger scripts under workspace/scripts/hostinger/ — RESOLVED

**Status**: completed

- **What:** Reorganize Hostinger-related scripts (SSH, SCP, email API, etc.) into a dedicated subdirectory under workspace/scripts/hostinger/ to improve structure and discoverability. This would involve moving existing scripts and updating all documentation, tool references, and skill files that point to the old locations.
- **Why:** Current Hostinger scripts are scattered across various locations (some in workspace/scripts/, others in workspace/scripts/hostinger/email-api/, etc.). A unified structure would make maintenance easier and reduce confusion.
- **Note:** The .state directory usage for monitoring scripts is acceptable for now but should be reconsidered during this reorganization — perhaps moving state files to workspace/memory/ with descriptive names (email_state.json, pr_status.json, etc.) to keep them separate from OpenClaw's internal state.

---

## [IDEA-023] Clarify internet-time skill script location in SKILL.md — RESOLVED

**Status**: completed

- **What:** The `internet-time` skill SKILL.md shows `scripts/get_swatch_time.py` as a relative path but doesn't clarify how to locate or run the script. Users trying to run it directly get a "No such file or directory" error because they don't know the script lives inside the skill's own directory tree.
- **Why:** The SKILL.md should make it clear that `scripts/` is relative to the skill's directory, not the workspace root. Since this is a public ClawHub skill, the fix should keep paths relative and add clarifying instructions (e.g. "run from the skill directory" or "the script is at `<skill-dir>/scripts/get_swatch_time.py`") rather than adding an absolute path that would be wrong on other machines.
- **Resolution (2026-08-06):** Fixed in v1.0.6 upload. Added a "Usage Notes" section that explicitly explains `scripts/` is relative to the skill directory, with examples for running from skill root vs. workspace root. Also fixed unicode corruption (garbled replacement chars before emoji), added Quick Reference table, Error Handling section, and Security Disclaimers. Changes committed and pushed to `github.com/kens-agents/internet-time` (master, commit `4d5d565`).

---

## [IDEA-022] Audit the 10day-forecast skill for potential publishing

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

## [IDEA-021] Seamless Node version upgrades

**Status**: pending

- **What:** Make Node version upgrades friction-free so that switching to a newer NVM-managed Node (e.g. `nvm use 24.x.x`) automatically updates all files and dependencies that currently hardcode the version. Today the workspace is pinned to v24.18.0 in three places: the service `ExecStart`/`PATH`, `openclaw.json`'s `tools.exec.pathPrepend`, and the NVM global packages (`clawhub`, `mermaid`, `@mermaid-js/mermaid-cli`). A future solution might use a single source of truth (e.g. a `NODE_VERSION` file and an install script that rewrites all dependent config files, or a wrapper that resolves `node` dynamically).
- **Why:** Upgrading Node currently requires coordinated edits across multiple files and reinstalling globals. That's brittle and easy to forget.

---

## [IDEA-020] Workspace Context Audit — RESOLVED

**Status**: completed

- **What:** A reusable procedure (local skill, unpublished) for auditing workspace context files against official OpenClaw best practices. Ensures injected files stay lean and offloaded docs stay current.
- **Procedure:**
  1. Inventory the important workspace files (MEMORY.md, TOOLS.md, AGENTS.md, SOUL.md, USER.md, BOOT.md, HEARTBEAT.md, IDENTITY.md)
  2. Read official OpenClaw docs for each file's purpose, budget, and best practices
  3. Review existing offloaded docs in `workspace/docs/` for completeness and staleness
  4. Review each system file for content that could be compressed or offloaded to `docs/`
  5. Create or update offloaded documents as needed
  6. Replace inlined content with links to offloaded docs
  7. Review README.md (operations manual) for outdated info
- **Why:** Workspace files are injected into every agent session. If they bloat, they waste token budget and may get truncated. The official docs have specific guidance (USER.md has a 4KB cap, directive format with observed dates; SOUL.md should be behavioral not encyclopedic; MEMORY.md should be curated not diary-style). A periodic audit keeps things tight.
- **Ongoing concern:** Automated scripts (e.g. `promote_scan.py`, `promote_to_memory.py`) can grow MEMORY.md over time by promoting entries from daily notes and learnings. Without periodic pruning, the file will eventually exceed its bootstrap budget and get truncated. This skill should be run periodically (e.g. monthly or when MEMORY.md exceeds ~50% of budget) to keep it lean.

---

## [IDEA-019] Voice capability for OpenClaw (STT/TTS)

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

## [IDEA-018] Manual IDEAS archive for pruning completed items

**Status**: pending

- **What:** Create `memory/archives/IDEAS-archive-YYYY-MM-DD.md` for offloading resolved/deprecated ideas from `IDEAS.md`. No automation needed — just a manual copy when the list gets long. Move completed items to the archive file and remove them from the active file.
- **Why:** IDEAS.md will grow over time. Resolved items clutter the active file and slow down lookups. Archiving keeps the active list focused on open ideas while preserving history.

---

## [IDEA-017] Add skill-card.md to internet-time skill

**Status**: pending

- **What:** The doc skills (bootstrap-docs, preact-docs) include a `skill-card.md` file with a structured description, methodology, and output format. The internet-time skill doesn't have one. Add it for consistency and completeness.
- **Why:** ClawHub may use skill-card.md for display/metadata. The doc skills have it, internet-time should too.
- **Note (2026-08-06):** Still pending. Not addressed in v1.0.6.

---

## [IDEA-016] Re-evaluate name and keywords for internet-time skill — RESOLVED

**Status**: completed

- **What:** The current name "internet-time" is descriptive but may not be easily discoverable on ClawHub. Consider alternative names (e.g. "swatch-beats", "beat-time") and add more keywords/tags to improve searchability (e.g. "swatch", "beats", "clock", "time-zone-free", "global-time").
- **Why:** ClawHub search is vector-based — better keywords and a more specific name could help users find it. "Internet time" is generic; "swatch beats" is more distinctive.
- **Resolution:** Added `--topics "swatch,beats,time,clock,internet-time"` on publish (v1.0.2). The skill now categorizes under "swatch" on the publisher profile page. Name stays as "internet-time" for now — it's clear and the topics handle discoverability.

---

## [IDEA-015] Review front-end offline registration UI/UX

**Status**: pending

- **What:** Audit and redesign the user-facing messaging and chrome for all offline/online registration paths in `pushupman`: new email online, existing email online (409 conflict), new email offline, existing email offline, network/proxy errors, and post-conflict login with data migration. Map each scenario to clear status indicators, actionable next steps, consistent copy, and accessibility concerns (focus management, ARIA live regions).
- **Why:** The current 409 conflict banner is functional but the overall flow has not been reviewed end-to-end. Users need to understand when their signup is pending, when it failed because the account already exists, and what to do next without confusion.

- **What:** Introduce separate `.env.local` / `.env.production` files (or a deployment config) for `pmserve` and `pushupman` so local development and production work without manual edits each deploy. For the backend this means `APP_URL`, `DB_DATABASE`, `SANCTUM_STATEFUL_DOMAINS`, `SESSION_DOMAIN`, and mail settings can switch automatically. For the frontend it means `VITE_API_BASE_URL` and build target are set per environment. Then build tooling (a script or GitHub Action) that deploys from `~/Agents/pmserve` to Hostinger with the right env file, runs `composer install`, `artisan migrate`, and uploads the SPA.
- **Why:** Today we edited `config/cors.php` and relied on manual `.env` uploads and manual `npm run build` + SCP. That is error-prone and requires remembering to revert or re-apply local settings. Environment-specific files plus an automated deploy script would make dev/prod parity reliable and repeatable.

---

## [IDEA-014] Tooling for Deployment — ESCALATED TO PROJECT

**Status**: pending

- **What:** Build a deployment pipeline for pushing the Pushup Manager stack (pmserve + pushupman) to production at `pm.kendawson.cloud`. Phased approach: local build script (A) → frontend-only mode → git-based deploy (D).
- **Spec:** `~/Agents/pmdocs/Tooling-For-Deployment.md`
- **Deck card:** Pushupman board, Backlog (id 76)

---

## [IDEA-013] Compare top ClawHub memory management skills

**Status**: pending

- **What:** Inspect the top 5 memory management skills on ClawHub and compare/contrast their approaches with our own pipeline. Candidates from search results:
  1. `memory-manager` (@marmikcfc) — 30,796 downloads
  2. `memory-tiering` (@sarielwang93) — 16,611 downloads
  3. `smart-memory-manager` (@ayalili) — 2,841 downloads
  4. `memory-reme` (@minybear) — ReMe-powered, cross-session + context compression
  5. `memory-pipeline` (@joe-rlo) — 3,675 downloads
- **Why:** We built our own capture → scan → promote → archive pipeline. Other skills may have good patterns we haven't considered (e.g. context compression, tiered storage, validation). Worth learning from before iterating further.

---

## [IDEA-012] Offload old memory files to private GitHub repo

**Status**: pending

- **What:** As `workspace/memory/` daily note files accumulate over time, move the oldest ones to a private GitHub repo instead of keeping them all locally. The agent can still access them via `web_fetch` or by cloning/pulling the repo when needed, but they stop consuming local disk.
- **Prerequisite:** Reorganize `memory/` from flat files (`memory/2026-07-29.md`) to a year/month hierarchy (`memory/2026/07/2026-07-29.md`) — like blog archives. This keeps the directory tidy and makes it natural to offload entire year/month folders when the time comes.
- **Why:** Daily notes grow indefinitely. Old ones are rarely needed in real-time but shouldn't be deleted — they're the raw source for `memory_search` and historical reference. A private repo gives durability + searchability without local clutter. Year/month grouping makes browsing and offloading intuitive.
- **Impact:** `promote_scan.py` and `archive_cleanups.py` would need their file-discovery glob updated to walk subdirectories. `memory_search` indexing should still work (OpenClaw indexes `memory/` recursively).

---

## [IDEA-011] Ensure forecast emoji is consistent across all days

**Status**: pending

- **What:** The 10-day forecast sometimes omits emoji for certain days because the upstream source does not provide one. Add a client-side mapping in the skill/fetch to assign a sensible default emoji for missing conditions so every day shows an icon.
- **Why:** Improves readability and visual consistency of the forecast output.

---

## [IDEA-010] Branding / styling pass

**Status**: pending

- **What:** integrate existing logos into the pushupman app and pmserve backend; define color palette, typography, and component style direction for both projects.
- **Why:** currently both projects use default Bootstrap / Laravel starter styling; a consistent brand identity makes the app feel finished and professional.

---

## [IDEA-009] pushupman / pmserve dashboard, profile, and server-sync features

**Status**: pending

- **What:** define what a new user should see after registration in the pushupman dashboard, plus future capabilities for the pmserve backend.
  - **Dashboard first-run view:** welcome heading / intro text, quick stats placeholder, CTA to start first exercise.
  - **Profile management:** change email, password, and full name from the app or backend.
  - **Server-synced data:** store pushup history/weights/settings on the server instead of localStorage, so data survives device changes.
  - **News / Announcements:** a backend DB table for site-wide messages shown on the dashboard.
- **Why:** moves pushupman from a local-only app to a real account-backed service.

---

## [IDEA-008] Extend git auto-deploy to other Hostinger sites

**Status**: pending

- **What:** the `jesusprayer.net` site already auto-deploys from its GitHub repo to Hostinger (git auto-deploy) — no manual FTP/SFTP. Ken noted he *could* wire his other Hostinger-hosted sites the same way but hasn't yet; finds it convenient.
- **Why:** fits Ken's deploy philosophy (GitHub = source of truth, site = deploy target). Auto-deploy makes the flow auditable and removes the manual/out-of-band FTP step (which risks clobbering, per the jp exception logic).

---

## [IDEA-007] Publish the meta-tool as a "docs-to-skill" generator skill

**Status**: completed

- **What:** Publish the meta-tool for creating skills from documentation sources as a reusable skill on ClawHub
- **Why:** So other users can generate documentation skills from their own documentation sources

---

## [IDEA-006] Nextcloud Tasks skill

**Status**: pending

- **What:** a dedicated skill for interacting with Nextcloud **Tasks** (VTODO) — list/add/update tasks, beyond the existing calendar + files coverage in the openclaw-nextcloud skill.
- **Why:** Ken asked (2026-07-15) whether a skill for Nextcloud tasks would make them easier to access "in the future." Currently the skill covers calendars + files, not tasks.

---

## [IDEA-005] SOLACE Network (long-term north-star)

**Status**: pending

- **What:** Ken's long-term vision — build his own OS + networking protocol under the SOLACE Network umbrella. Already a card on the Deck `Projects` board (Long Term stack).
- **Why:** stated aspiration; not a task yet.

---

## [IDEA-004] Hostinger official MCP server adoption — RESOLVED

**Status**: completed

- **What:** set up Hostinger's official **`hostinger-api-mcp`** (self-hosted Node, 139 tools / 8 binaries) to give agents access to Ken's Hostinger account — domains, hosting, VPS, DNS, websites. Use it INSTEAD of rolling our own per-function tools (our custom 3-tool read-only server is deprecated, done-for-now).
- **Sequencing (Ken's takeaway 2026-07-18):** this is the FIRST Hostinger MCP step. Adopt `hostinger-api-mcp` before anything else Hostinger-MCP. It does NOT include Agentic Mail (separate server — see IDEA-007).
- **Token discipline:** source `HOSTINGER_API_TOKEN` from `pass show hostinger-api-token`; never hardcode in openclaw.json.

---

## [IDEA-003] Memory promote-scan: auto-promote clear-cut facts

**Status**: completed

- **What:** currently report-only. Could allow auto-promotion of unambiguous durable facts (e.g. "branch protection verified on 7 repos") into MEMORY.md without manual approval.
- **Why:** reduces friction; some facts are obviously durable.

---

## [IDEA-002] Memory promote-scan: multi-channel delivery

**Status**: pending

- **What:** cron `memory-promote-scan` currently announces only to Telegram. If Ken is on the web UI (different session/channel), he misses it. Could add a second delivery target or broadcast to all active sessions.
- **Why:** Ken sometimes works from web UI, not just phone/Telegram.

---

## [IDEA-001] Rotate / archive scan-log.jsonl

**Status**: pending

- **What:** `scripts/memory/scan-log.jsonl` is append-only (one line per cron run, ~90/month). Add rotation: when it exceeds N lines (or monthly), move current to `scan-log-YYYY-MM.jsonl` and start fresh.
- **Why:** prevents unbounded growth; keeps the run trail readable + greppable.

---
