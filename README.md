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
| `promote_to_memory.py` | Promote pending `.learnings/` entries to `MEMORY.md`. | Manual / `weekly_promoter.sh` |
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

### Memory search

Semantic search over memory is powered by a **local embedding model** — no
external API key is needed. OpenClaw is configured with:

```json
{
  "memorySearch": {
    "provider": "local",
    "local": {
      "modelPath": "~/.node-llama-cpp/models/nomic-embed-text-v1.5.Q5_K_M.gguf"
    },
    "sources": ["memory", "sessions"]
  }
}
```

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
- **How-tos and tool gotchas belong in `TOOLS.md`.** Environment-specific
  procedures and caveats live there.
- **Link to `docs/` for detail.** Keep injected context files compact.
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
| `docs/` | Workspace reference docs: `deck-methodology.md` (Deck conventions + format tool), `hostinger-api.md` (three-layer API + token separation), `format-tool.md` (shell-safe text formatting). |
| `avatars/` | Agent avatar images. |

**Filing rule (where does a note belong?):**
- *Verified, settled truth* → `MEMORY.md`
- *How-to / gotcha* → `TOOLS.md`
- *Detailed reference guide* → `docs/`
- *Undecided / future idea, no plan* → `IDEAS.md`
- *Daily timeline* → `memory/YYYY-MM-DD.md`
- *Error/correction/feature* → `.learnings/`

---

## 3. Connected services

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

## 4. Backup strategy (4 independent copies)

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

## 5. Scripts (`scripts/`)

See `scripts/README.md` for the index. Key entries:

| Path | Purpose |
|------|---------|
| `backup/usb/` | USB thumb-drive full backup (disaster recovery). Manual, `--dry-run` default. |
| `backup/github/` | Hourly GitHub brain-repo sync. Cron at `:05`. |
| `hostinger/` | Official MCP server + Agentic Mail CLI wrapper. |
| `memory/` | promote_scan cron (10/15/21 ET). |
| `text-formatter/` | Shell-safe multi-line text for CLI. Installed system-wide as `format`. |

Each subfolder has a README with usage details.

---

## 6. Cron jobs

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

## 7. Agent→Ken code workflow (canonical)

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

## 8. Recovery

**From GitHub (code/brain):** clone `kens-agents/openclaw-workspace` → place at
`~/openclaw/workspace`.

**From USB (full disaster recovery):** fresh OpenClaw install → untar
`workspace/` → `gpg -d openclaw.json.gpg > ~/.openclaw/openclaw.json` → restore
Hostinger Mail API config + `pass` store + `startup-gpg.sh`. Full steps in
`scripts/backup/usb/README.md`. For package versions, see `scripts/backup/packages.txt`.

**From CloneZilla (full disk image):** once per month Ken images the **entire drive** with CloneZilla — a complete offline snapshot that also captures all Nextcloud files. Image size varies with what's on the disk (most recent: 2026-07-17). This is the deepest recovery layer and is only used after **hardware failure**: restore by installing a replacement drive, booting CloneZilla from a USB stick, plugging in the external drive, and pointing it at the backup image.

---

## 9. Notes / conventions

- **Ideas vs. tasks:** brainstorm → `IDEAS.md` → decision → Nextcloud Tasks →
  project-scale → Deck (Idea Hopper) → per-project board. Deck is authoritative
  for project state.
- **Memory promotion:** the `memory-promote-scan` cron surfaces candidates from
  daily notes into IDEAS/MEMORY; Ken reviews at 10/15/21.
- **Self-improvement hook:** active (`~/.openclaw/hooks/self-improvement/`) —
  sweeps sessions for errors into `.learnings/ERRORS.md`.
- **Regenerable / excluded from repo:** `weather/10-day-weather.json`,
  `openclaw-workspace-state.json`, `.send_log.json`, `packages.txt` (via `.gitignore`).
