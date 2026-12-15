# OpenClaw Workspace — Operations Manual

Your agent "brain." This is the private workspace that backs up Ken's OpenClaw
setup: persona docs, memory, scripts, skills, and the cron automation that
keeps it all safe. This file is the **overview / map** — where things live,
how they work, and how to recover.

---

## 1. OpenClaw Memory System

The workspace uses a tiered memory system: raw daily notes and learnings are
scanned, promoted into durable `MEMORY.md` rules, and archived once resolved or
stale.

### Memory flow

![Memory system flowchart](scripts/memory/memory-system-flow.png)

### Memory files

| Path | Purpose |
|------|---------|
| `MEMORY.md` | Curated long-term rules and standing decisions. Loaded at session start. Kept small and concise. |
| `memory/YYYY-MM-DD.md` | Daily timeline logs — raw "what happened when." Indexed for `memory_search`. |
| `.learnings/LEARNINGS.md` | Pending lessons, corrections, and best practices waiting for promotion. |
| `.learnings/ERRORS.md` | Errors and mistakes captured by the self-improvement hook. |
| `.learnings/FEATURE_REQUESTS.md` | Ideas for missing capabilities. |
| `memory/archives/` | Archived `.learnings/` entries older than 30 days, grouped by file and date. |

### Memory scripts (`scripts/memory/`)

| Script | Purpose | Schedule |
|--------|---------|----------|
| `promote_scan.py` | Scan `memory/*.md` (last 7 days) for durable-fact candidates not yet in `MEMORY.md`. | Cron at 10:00, 15:00, 21:00 ET |
| `promote_to_memory.py` | Promote pending `.learnings/` entries to `MEMORY.md`. Uses file locking and re-reads MEMORY.md before writing to avoid conflicts with dreaming. | Manual / `weekly_promoter.sh` |
| `archive_cleanups.py` | Archive resolved/stale `.learnings/` entries older than `--days`. | Weekly via `weekly_promoter.sh` |
| `weekly_promoter.sh` | Orchestrate archive → scan → promote workflow. | Weekly (manual or cron) |

### How it works

1. **Capture** — Daily notes go to `memory/YYYY-MM-DD.md`; corrections and errors
go to `.learnings/`.
2. **Scan** — `promote_scan.py` reads recent daily notes and surfaces candidates
worth promoting. `weekly_promoter.sh` runs the full weekly review.
3. **Promote** — `promote_to_memory.py` moves high-priority or approved learnings
into `MEMORY.md`.
4. **Archive** — `archive_cleanups.py` moves old, resolved, or promoted entries to
`memory/archives/LEARNINGS-archive-YYYY-MM-DD.md` and similar.

### Concurrency with Dreaming

OpenClaw's built-in **dreaming** feature (`memory-core` plugin) also promotes daily notes to `MEMORY.md` via a background sweep (light → REM → deep phases). To prevent conflicts:

- **`promote_to_memory.py` re-reads `MEMORY.md` right before writing** so it doesn't overwrite changes made by dreaming since the initial read.
- **File locking** (`fcntl.flock` on `MEMORY.md.lock`) ensures only one process writes at a time.
- Dreaming and the custom pipeline both target `MEMORY.md`, but the lock + re-read pattern makes them safe to run concurrently.

See `scripts/memory/promote_to_memory.py` for the implementation.

### Memory search

Semantic search over memory is powered by a **local embedding model** — no
external API key needed. OpenClaw uses `nomic-embed-text-v1.5.Q5_K_M.gguf`
via `node-llama-cpp`, configured in `openclaw.json` under `memorySearch`.

- The gateway indexes `MEMORY.md`, daily notes, and session transcripts
  automatically.
- If the index breaks after a model/provider change, rebuild it with:
  `openclaw memory status --index --agent main`.
- `grep`/`read` on files still works as a fallback.

### Best practices (from OpenClaw docs)

- **MEMORY.md is not a diary.** Keep only durable "always/never" rules.
- **Profile facts belong in `USER.md`.** Preferences, communication style, and
  verified personal facts live there.
- **Workflow and behavior rules belong in `AGENTS.md`.** How the agent operates,
  red lines, and tool conventions go there.
- **How-tos and tool gotchas belong in the `## Tools` section of `AGENTS.md`.** Environment-specific
  procedures and caveats live there.
- **Link to `docs/` for detail.** Keep injected context files compact.
- **Follow links when you need detail.** When a main file references a `docs/`
  file, read that file before acting on the information.
- **Supersede in place.** When a preference or rule changes, update the
  existing entry; don't append contradictory entries.
- **Review and prune.** Use `weekly_promoter.sh` or heartbeats to archive stale
  entries and keep `MEMORY.md` current.

---

## 2. What lives here

| Path | What it is |
|------|-----------|
| `AGENTS.md` | Workspace rules: how to behave, file-filing rules, red lines. |
| `SOUL.md` | Agent persona + communication style (closing-phrase rules, mood-matching). |
| `USER.md` | About Ken — working style ("thinks out loud"), contact, email. Detail in `docs/email-setup.md`. |
| `MEMORY.md` | **Durable standing rules** — the canonical "always/never" truths. |
| `## Tools` section of `AGENTS.md` | Environment-specific how-tos + tool gotchas. Detail in `docs/`. |
| `IDEAS.md` | Forward-looking / theoretical ideas with **no solid plan yet**. |
| `IDENTITY.md` | Agent name/vibe/avatar. |
| `BOOT.md` | Session startup checklist — read on every new session or cold start. |
| Heartbeat (automations) | Heartbeat checklist managed via automations (periodic agent turns in main session). |
| `memory/` | Daily timeline logs (`YYYY-MM-DD.md`). Raw "what happened when." |
| `.learnings/` | Self-improvement logs: `ERRORS.md`, `LEARNINGS.md`, `FEATURE_REQUESTS.md`. |
| `skills/` | Installed skills (see §5 below). |
| `scripts/` | Utility scripts (weather, backup, memory scan, Hostinger tools). See §6. |
| `docs/` | Workspace reference docs (see §4 below). |
| `avatars/` | Agent avatar images. |

**Filing rule (where does a note belong?):**
- *Verified, settled truth* → `MEMORY.md`
- *How-to / gotcha* → `## Tools` section of `AGENTS.md`
- *Detailed reference guide* → `docs/`
- *Undecided / future idea, no plan* → `IDEAS.md`
  - **Note**: Always use the `idea-manager` skill to interact with IDEAS.md — never edit it directly to prevent format drift.
- *Daily timeline* → `memory/YYYY-MM-DD.md`
- *Error/correction/feature* → `.learnings/`

---

## 3. Connected services

| Service | How it's wired | Used for |
|---------|---------------|----------|
| **GitHub** (`kens-agents`) | `gh` CLI, authed as `kens-agents`. Git identity: `Ken's Agents <agents@kendawson.cloud>`. | Agent brain backup repo `kens-agents/openclaw-workspace`; fork+PR code workflow to `kendawson-online/*`. |
| **Nextcloud** (`nextcloud@kendawson.cloud`) | `skills/@keithvassallomt/openclaw-nextcloud/` — token from `pass`. | Tasks (to-do tracking), Deck (project tracking), Files, Notes. |
| **Hostinger** (domains/Mail) | Official MCP server `hostinger-api` (npm, global) + consolidated skill `skills/hostinger/`. | Domain/website portfolio (MCP) + email operations (CLI wrapper). |
| **Hostinger Mail API** | CLI wrapper at `skills/hostinger/scripts/mail/hostinger_mail.py`, authed with `hostinger-api-token-email`. | Agent's own mailbox `agents@kendawson.cloud`. `bert@kendawson.cloud` forwards to this. Real-time webhook delivery via Cloudflare Tunnel → OpenClaw Gateway hooks → `check_email.py --read` (optional; cron `check-email-inbox` runs every 2h as primary/fallback). |
| **Cloudflare** | MCP servers `cloudflare` (API) and `cloudflare-docs` (documentation). | Read/inspect Cloudflare resources freely; make changes only with Ken's explicit approval. |
| **Telegram** | OpenClaw channel `telegram:8563113206`. | Cron alerts + direct chat. |
| **WebChat** | OpenClaw built-in web chat. | Direct chat via Control UI. |

Secrets (tokens, `openclaw.json`, `~/.password-store`) come from `pass` — never
hardcoded, never committed. The workspace repo is the **versioned brain only**;
secrets live off-GitHub. See `docs/credentials.md` for the full entry table.

---

## 4. Reference docs (`docs/`)

| File | Purpose |
|------|---------|
| `closing-phrases.md` | Rotating sign-off phrases and mood-matching rules |
| `credentials.md` | Full `pass` entry table, GPG unlock notes, shell gotchas |
| `deck-methodology.md` | Nextcloud Deck conventions, two-tier model, format tool usage |
| `dev-workspace.md` | Dev workspace setup (~/Agents/, port 1337, Apache2 vhost) |
| `email-setup.md` | Mailbox routing, public/private alias rules, previous mailbox notes |
| `format-tool.md` | Shell-safe multi-line text formatting for CLI |
| `github-workflow.md` | Full canonical fork+PR workflow, git conventions, PAT details |
| `hostinger-api.md` | Three-layer API architecture, token separation, MCP server details |
| `hostinger/webhook-troubleshooting.md` | Webhook pipeline troubleshooting guide (paused webhooks, auth mismatches, stale state files) |
| `laravel-boost.md` | Boost MCP tools, two-stack convention (pmserve vs pushupman), skills |
| `memory/memory-search.md` | How memory semantic search works and how to rebuild the index |
| `memory/promotion-targets.md` | Where to promote different kinds of learnings |
| `memory/promotion-workflow.md` | Promotion scripts and concurrency with dreaming |

---

## 5. Installed skills (`skills/`)

### Core skills

| Skill | Purpose |
|-------|---------|
| `deck-date-sync` | Sync GitHub repo dates to Nextcloud Deck cards |
| `github` | GitHub CLI operations (issues, PRs, CI) |
| `github-agent-workflow` | Fork+PR workflow for agent→Ken code contributions |
| `hostinger` | Consolidated Hostinger skill — domains, WHOIS, mail CLI, DNS, SSH/SCP file ops. See §3. |
| `idea-manager` | Structured CLI for managing IDEAS.md with validation and atomic writes |
| `search-clawdocs` | Unified OpenClaw documentation retrieval (discovers docs path via clawddocs scripts, fetches via web_fetch) |
| `self-improving-agent` | Learnings, errors, and feature request capture |
| `skills-creator` | Skill creation guidance and review |
| `workspace-context-audit` | Periodic audit of workspace files against best practices |

### Design & UX skills

| Skill | Purpose |
|-------|---------|
| `colors` | Accessible color palettes with contrast ratios |
| `design` | Visual design rules (hierarchy, spacing, type, color, layout) |
| `steve-krug-ux-audit` | UX audit using Steve Krug's methodology |
| `svg` | SVG creation and optimization |
| `typography` | Type scale, leading, tracking, optical sizes |
| `ui` | UI design (clear, consistent, polished) |
| `ux` | UX design and analysis |

### Dev skills

| Skill | Purpose |
|-------|---------|
| `docker-essentials` | Docker container management and debugging |
| `mermaid-diagrams` | Software diagrams using Mermaid syntax |
| `vite` | Vite configuration and optimization |
| `vue` | Vue 3 app building, debugging, and review |

### ClawHub publishing skills

| Skill | Purpose |
|-------|---------|
| `clawhub-publish-conventions` | Publishing conventions for ClawHub |
| `clawhub-publish-mother-skill` | Mother skill for ClawHub publishing |

### @kens-agents (scoped installs)

| Skill | Purpose |
|-------|---------|
| `@kens-agents/bootstrap-docs-v5-3-8` | Bootstrap 5.3.8 documentation reference |
| `@kens-agents/idea-manager` | Idea Manager (ClawHub install of the same skill listed under Core) |
| `@kens-agents/internet-time` | Swatch Internet Time in beats (@000–@999) |
| `@kens-agents/preact-docs-v10-29-7` | Preact v10.29.7 documentation reference |

### @keithvassallomt (scoped installs)

| Skill | Purpose |
|-------|---------|
| `@keithvassallomt/openclaw-nextcloud` | Nextcloud (Notes, Tasks, Calendar, Files, Deck) | v0.4.2 — Content-Type fixes for all DELETE requests included in upstream |

---

## 6. Scripts (`scripts/`)

See `scripts/README.md` for the full index. Key entries:

| Path | Purpose |
|------|---------|
| `backup/usb/` | USB thumb-drive full backup (disaster recovery). Manual, `--dry-run` default. |
| `backup/github/` | Hourly GitHub brain-repo sync. Cron at `:05`. |
| `skills/hostinger/` | Consolidated Hostinger skill (mail CLI, SSH/SCP, setup, API specs). MCP server is global npm (`hostinger-api-mcp`). See §3 + `skills/hostinger/SKILL.md`. |
| `memory/` | promote_scan cron (10/15/21 ET). |
| `text-formatter/` | Shell-safe multi-line text for CLI. Installed system-wide as `format`. |
| `skills/hostinger/scripts/ssh_hostinger.py` | Run a command on Hostinger shared server via pexpect SSH. |
| `skills/hostinger/scripts/scp_hostinger.py` | SCP files to/from Hostinger shared server via pexpect. |

Each subfolder has a README with usage details.

---

## Node.js runtime environment

Node is managed by **NVM**, not the system Node at `/usr/bin/node`. The workspace is pinned to **Node v24.22.1** because the global packages OpenClaw depends on are installed under that NVM prefix.

### Why it's pinned

- LMDE 7 ships a system Node at `/usr/bin/node`. A system update installed **v24.19.0** there.
- Ken also installed **v24.19.0** in NVM as a future upgrade path.
- Global packages (`clawhub`, `mermaid`, `@mermaid-js/mermaid-cli`) are installed under `/home/ken/.nvm/versions/node/v24.22.1/lib`.
- Until those globals are migrated to a newer Node version, the gateway and agent `exec()` must use **v24.22.1**.

### How it's pinned

1. **NVM active version**
   ```bash
   nvm use 24.22.1
   ```
   Confirm with `nvm current` and `node -v`.

2. **`~/.config/systemd/user/openclaw-gateway.service`**
   - `ExecStart` points directly at the pinned binary:
     ```ini
     ExecStart=/home/ken/.nvm/versions/node/v24.22.1/bin/node /home/ken/.nvm/versions/node/v24.22.1/lib/node_modules/openclaw/dist/index.js gateway --port 18789
     ```
   - `Environment=PATH=...` starts with the v24.22.1 bin directory so any subprocess spawned by the gateway resolves `node` to the same version:
     ```ini
     Environment=PATH=/home/ken/.nvm/versions/node/v24.22.1/bin:/usr/bin:/usr/local/bin:/bin:...
     ```

3. **`~/.openclaw/openclaw.json`**
   ```json
   {
     "tools": {
       "exec": {
         "pathPrepend": ["/home/ken/.nvm/versions/node/v24.22.1/bin"]
       }
     }
   }
   ```
   This ensures `exec` calls from the agent resolve `node`/`npm` from the pinned version first.

### Verifying

In a fresh exec context, `node -v` should return `v24.22.1` and `npm list -g --depth=0` should show `clawhub`, `mermaid`, and `@mermaid-js/mermaid-cli` under `/home/ken/.nvm/versions/node/v24.22.1/lib`.

### Upgrading Node

To move to a newer Node version:
1. Install the new version in NVM: `nvm install 24.x.x`.
2. **Migrate global packages** to the new version. Currently that includes `clawhub`, `mermaid`, and `@mermaid-js/mermaid-cli` (verify with `npm list -g --depth=0`):
   ```bash
   nvm use 24.x.x
   npm install -g clawhub mermaid @mermaid-js/mermaid-cli
   ```
3. Update `ExecStart`, the service `PATH`, and `openclaw.json`'s `tools.exec.pathPrepend` to the new `/home/ken/.nvm/versions/node/v24.x.x/bin` path.
4. Restart the gateway and verify `node -v` inside an agent exec turn.

---

## 7. Backup strategy (4 independent copies)

| Copy | Where | How | Trigger |
|------|-------|-----|---------|
| **Local workspace** | `~/openclaw/workspace` | Live files | continuous |
| **GitHub brain repo** | `kens-agents/openclaw-workspace` (private) | `scripts/backup/github/hourly_github_backup.sh` | `hourly-github-backup` cron (`:05` every hour) |
| **USB drive** | `/media/ken/USB STICK/openclaw-backups/` | `scripts/backup/usb/openclaw_backup.py --run` | manual (Ken plugs in drive) |
| **CloneZilla disk image** | offline full-drive image (includes all Nextcloud files) | CloneZilla full-drive image | monthly (most recent: 2026-07-17) |

**GitHub backup** — auto-commits + pushes uncommitted changes hourly. No-op
when clean. Silent unless it **fails** (then alerts Telegram). Manual push also
available on request (`git add -A && commit && push origin master`).

**USB backup** — manifest-driven; archives `workspace/`, GPG-encrypts
`openclaw.json`, copies to drive. Defaults to `--dry-run` (safe). Full restore
steps in `scripts/backup/usb/README.md`.

**Ken's deploy philosophy:** code lives in **GitHub** (source of truth), deployed
to the website. The live site is a *deploy target*, not the backup. If anything
breaks, there's always a local + GitHub copy.

---

## 8. Cron jobs

| Name | Schedule (ET) | What it does | Alert on |
|------|---------------|--------------|----------|
| `check-email-inbox` | Every 2h | Checks Hostinger mailbox for new emails. | Telegram on failure |
| `bi-hourly-github-backup` | `5 * * * *` | Pushes workspace to GitHub. | Telegram on failure |
| `memory-promote-scan` | `0 10,15,21 * * *` | **DISABLED 2026-08-26.** Scanned memory for promotion candidates; too many false positives polluted MEMORY.md. Manual curation only. | Telegram on failure |
| `Memory Dreaming Promotion` | `0 3 * * *` | Automated memory consolidation sweep. | Telegram on failure |
| `weather-cache-update-first-run` | `30 6 * * *` | [DISABLED] Refreshes 10-day forecast cache. | Telegram on failure |
| `weather-cache-update-second-run` | `30 18 * * *` | [DISABLED] Refreshes 10-day forecast cache. | Telegram on failure |
| `weather-condition-log-first-run` | `0 7 * * *` | [DISABLED] Logs forecast conditions to condition-log.jsonl. | Silent (no alert) |
| `weather-condition-log-second-run` | `0 19 * * *` | [DISABLED] Logs forecast conditions to condition-log.jsonl. | Silent (no alert) |

> **Cron gotcha (learned the hard way):** `trigger.script` is **code-evaluated**,
> not a shell command — never put `cd … && …` or pipes in it (throws
> `SyntaxError`). Use `trigger: null` + a self-contained `payload.message`
> instead. See `.learnings/ERRORS.md` `ERR-20260718-003`.

---

## 9. Agent→Ken code workflow (canonical)

1. Source of truth: `kendawson-online/<project>`. `kens-agents/<project>` is a **fork**.
2. Sync fork `main`, branch off it (`feat/…`, `test/…`).
3. Local work in `~/Agents/<project>/`. Self-inspect on `:1337` (confirm first).
4. Commit + push to `kens-agents/<project>` (**never** `kendawson-online`).
5. Open PR: `gh pr create --repo kendawson-online/<project> --head kens-agents:<branch> --base main`.
6. Notify Ken with `@mention` (`@kendawson-online`) — formal review request doesn't fire on owner-owned repos.
7. Ken reviews/merges. Agent never merges into `kendawson-online`.

**Browser self-inspection:** start a dev server on **port 1337** (loopback),
check console, verify diff. Confirm before starting any listener.

Full details in `docs/github-workflow.md`.

---

## 10. Recovery

**From GitHub (code/brain):** clone `kens-agents/openclaw-workspace` → place at
`~/openclaw/workspace`.

**From USB (full disaster recovery):** fresh OpenClaw install → untar
`workspace/` → `gpg -d openclaw.json.gpg > ~/.openclaw/openclaw.json` → restore
Hostinger Mail API config + `pass` store + `startup-gpg.sh`. Full steps in
`scripts/backup/usb/README.md`. For package versions, see `scripts/backup/packages.txt`.

**From CloneZilla (full disk image):** once per month Ken images the **entire drive** with CloneZilla — a complete offline snapshot that also captures all Nextcloud files. Image size varies with what's on the disk (most recent: 2026-07-17). This is the deepest recovery layer and is only used after **hardware failure**: restore by installing a replacement drive, booting CloneZilla from a USB stick, plugging in the external drive, and pointing it at the backup image.

---

## 11. Notes / conventions

- **Session startup:** read `BOOT.md` on every new session or cold start before doing user work.
- **Ideas vs. tasks:** brainstorm → `IDEAS.md` → decision → Nextcloud Tasks → project-scale → Deck (Idea Hopper) → per-project board. Deck is authoritative for project state.
- **Memory promotion:** the `memory-promote-scan` cron is **disabled as of 2026-08-26** (too many false positives polluted MEMORY.md). Use the `Memory Dreaming Promotion` cron (3 AM) for automated consolidation, and manual edits to MEMORY.md for anything else.
- **Self-improvement hook:** active (`~/.openclaw/hooks/self-improvement/`) — sweeps sessions for errors into `.learnings/ERRORS.md`.
- **Paid external API tools blocked:** `tools.deny: ["music_generate", "image_generate", "video_generate"]` in `openclaw.json` + Tool Use Rules in `AGENTS.md` prevent models from hallucinating paid API calls (enforced at policy layer + prompt guidance).
- **Regenerable / excluded from repo:** `openclaw-workspace-state.json`, `.send_log.json`, `packages.txt` (via `.gitignore`).
