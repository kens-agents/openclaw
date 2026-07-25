# OpenClaw Workspace — Operations Manual

Your agent "brain." This is the private workspace that backs up Ken's OpenClaw
setup: persona docs, memory, scripts, skills, and the cron automation that
keeps it all safe. This file is the **overview / map** — where things live,
how they work, and how to recover.

---

## 1. What lives here

| Path | What it is |
|------|-----------|
| `AGENTS.md` | Workspace rules: how to behave, file-filing rules, red lines. |
| `SOUL.md` | Agent persona + communication style (closing-phrase rules, mood-matching). |
| `USER.md` | About Ken — working style ("thinks out loud"), contact, email setup. |
| `MEMORY.md` | **Durable standing rules** — the canonical "always/never" truths. |
| `TOOLS.md` | Environment-specific how-tos + tool gotchas (shell, cron, Nextcloud, git). |
| `IDEAS.md` | Forward-looking / theoretical ideas with **no solid plan yet**. |
| `IDENTITY.md` | Agent name/vibe/avatar. |
| `HEARTBEAT.md` | Heartbeat template (empty = no scheduled heartbeat calls). |
| `memory/` | Daily timeline logs (`YYYY-MM-DD.md`). Raw "what happened when." |
| `.learnings/` | Self-improvement logs: `ERRORS.md`, `LEARNINGS.md`, `FEATURE_REQUESTS.md`. |
| `skills/` | Installed skills: `clawddocs`, `github`, `github-agent-workflow`, `openclaw-nextcloud`, `self-improving-agent`, `skills-creator`, `10day-forecast`. |
| `scripts/` | Utility scripts (weather, backup, memory scan, Hostinger tools). See §4. |
| `docs/` | Workspace-specific reference documentation (detailed guides, API specs). |
| `avatars/` | Agent avatar images. |

**Filing rule (where does a note belong?):**
- *Verified, settled truth* → `MEMORY.md`
- *How-to / gotcha* → `TOOLS.md`
- *Undecided / future idea, no plan* → `IDEAS.md`
- *Daily timeline* → `memory/YYYY-MM-DD.md`
- *Error/correction/feature* → `.learnings/`

---

## 2. Connected services

| Service | How it's wired | Used for |
|---------|---------------|----------|
| **GitHub** (`kens-agents`) | `gh` CLI, authed as `kens-agents` (noreply git identity). | Agent brain backup repo `kens-agents/openclaw-workspace`; fork+PR code workflow to `kendawson-online/*`. |
| **Nextcloud** (`nextcloud@kendawson.cloud`) | `skills/openclaw-nextcloud/` — token from `pass`. | Tasks (to-do tracking), Deck (project tracking), Files, Notes. |
| **Hostinger** (domains/Mail) | Official MCP server `hostinger-api` (npm package) + CLI wrapper `scripts/hostinger/email-api/`. | Domain/website portfolio (MCP) + email operations (CLI wrapper). |
| **Hostinger Mail API** | CLI wrapper at `scripts/hostinger/email-api/hostinger_mail.py`, authed with `hostinger-api-token-email`. | Agent's own mailbox `agents@kendawson.cloud` (no longer shared with Nextcloud). `bert@kendawson.cloud` forwards to this. |
| **Telegram** | OpenClaw channel `telegram:8563113206`. | Cron alerts + direct chat. |

Secrets (tokens, `openclaw.json`, `~/.password-store`) come from `pass` — never
hardcoded, never committed. The workspace repo is the **versioned brain only**;
secrets live off-GitHub.

---

## 3. Backup strategy (4 independent copies)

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

## 4. Scripts (`scripts/`)

| Path | Purpose | Cadence |
|------|---------|---------|
| `10day-forecast/fetch.py` | Fetches Wunderground 10-day forecast → `10-day-weather.json`. No API key. | `10-day-weather-cache` cron (06:30 ET). |
| `backup/usb/openclaw_backup.py` | USB thumb-drive full backup (disaster recovery). `--dry-run` default. | manual. |
| `backup/github/hourly_github_backup.sh` | Hourly GitHub brain-repo sync. | `hourly-github-backup` cron (`:05`). |
| `memory/promote_scan.py` | Scans `memory/*.md` (7d) for durable-fact candidates → `memory/scan-log.jsonl`. Report-only. | `memory-promote-scan` cron (10:00/15:00/21:00 ET). |
| `hostinger/email-api/hostinger_mail.py` | Hostinger Mail API CLI wrapper (send/read/signature/cooldown). | on-demand. |
| `backup/packages.txt` | Disaster recovery reference for npm/Python package versions. | updated by backup script. |

See `scripts/README.md` for the full per-script reference.

---

## 5. Cron jobs

| Name | Schedule (ET) | What it does | Alert on |
|------|---------------|--------------|----------|
| `hourly-github-backup` | `5 * * * *` | Pushes workspace to GitHub. | failure only |
| `10-day-weather-cache` | `30 6 * * *` | Refreshes forecast cache. | never (silent) |
| `memory-promote-scan` | `0 10,15,21 * * *` | Scans memory for promotion candidates. | candidates found |

> **Cron gotcha (learned the hard way):** `trigger.script` is **code-evaluated**,
> not a shell command — never put `cd … && …` or pipes in it (throws
> `SyntaxError`). Use `trigger: null` + a self-contained `payload.message`
> instead. See `.learnings/ERRORS.md` `ERR-20260718-003`.

---

## 6. Agent→Ken code workflow (canonical)

1. Source of truth: `kendawson-online/<project>`. `kens-agents/<project>` is a **fork**.
2. Sync fork `main`, branch off it (`feat/…`, `test/…`).
3. Local work in `~/Agents/<project>/`. Self-inspect on `:1337` (confirm first).
4. Commit + push to `kens-agents/<project>` (**never** `kendawson-online`).
5. Open PR: `gh pr create --repo kendawson-online/<project> --head kens-agents:<branch> --base main`.
6. Notify Ken with `@mention` (`@kendawson-online`) — formal review request doesn't fire on owner-owned repos.
7. Ken reviews/merges. Agent never merges into `kendawson-online`.

**Browser self-inspection:** start a dev server on **port 1337** (loopback),
check console, verify diff. Confirm before starting any listener.

---

## 7. Recovery

**From GitHub (code/brain):** clone `kens-agents/openclaw-workspace` → place at
`~/openclaw/workspace`.

**From USB (full disaster recovery):** fresh OpenClaw install → untar
`workspace/` → `gpg -d openclaw.json.gpg > ~/.openclaw/openclaw.json` → restore
Hostinger Mail API config + `pass` store + `startup-gpg.sh`. Full steps in
`scripts/backup/usb/README.md`. For package versions, see `scripts/backup/packages.txt`.

**From CloneZilla (full disk image):** once per month Ken images the **entire drive** with CloneZilla — a complete offline snapshot that also captures all Nextcloud files. Image size varies with what's on the disk (most recent: 2026-07-17). This is the deepest recovery layer and is only used after **hardware failure**: restore by installing a replacement drive, booting CloneZilla from a USB stick, plugging in the external drive, and pointing it at the backup image.

---

## 8. Notes / conventions

- **Ideas vs. tasks:** brainstorm → `IDEAS.md` → decision → Nextcloud Tasks →
  project-scale → Deck (Idea Hopper) → per-project board. Deck is authoritative
  for project state.
- **Memory promotion:** the `memory-promote-scan` cron surfaces candidates from
  daily notes into IDEAS/MEMORY; Ken reviews at 10/15/21.
- **Self-improvement hook:** active (`~/.openclaw/hooks/self-improvement/`) —
  sweeps sessions for errors into `.learnings/ERRORS.md`.
- **Regenerable / excluded from repo:** `weather/10-day-weather.json`,
  `openclaw-workspace-state.json`, `.send_log.json`, `packages.txt` (via `.gitignore`).
