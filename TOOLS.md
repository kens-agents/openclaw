# TOOLS.md - Local Notes

Environment-specific how-tos, gotchas, and configuration. No speculation — only verified truth about how things work in this setup. Detailed guides live in `docs/` and subfolder READMEs; this file is compact pointers + rules.

---

## Shell Multi-Line Text — `format` tool

- **Command:** `format /tmp/desc.md` (installed at `/usr/local/bin/format`)
- **Source:** `scripts/text-formatter/format.py` — after editing, recopy: `sudo cp scripts/text-formatter/format.py /usr/local/bin/format`
- **Usage:** always wrap in double quotes: `--description "$(format /tmp/desc.md)"`
- **Full docs:** `docs/format-tool.md`

## Shell Utilities — `jq`

- Installed system-wide. Use for JSON inspection/transformation instead of `python3 -c`.
- Prefer `jq` over ad-hoc Python for simple JSON parsing — avoids heredoc pipe garbling issues.

## OpenClaw Memory Search

Uses local embedding model (`nomic-embed-text-v1.5.Q5_K_M.gguf`); no external API key needed. See `docs/memory/memory-search.md` for rebuild/promotion commands and `docs/memory/promotion-workflow.md` for the dreaming/promotion pipeline.

## OpenClaw Cron Gotchas

- **`trigger.script` is CODE-evaluated, NOT a shell command.** No `&&`, pipes, or `cd` in it — throws `SyntaxError`. Use `trigger: null` + `payload.message` instead. See `.learnings/ERRORS.md` ERR-20260718-003.
- **`delivery.mode: "announce"` on isolated agentTurn cron jobs posts agent thoughts to chat channels** — noisy for background maintenance tasks. Use `delivery.mode: "none"` for silent background work (memory scans, backups, cache refreshes). Only use `"announce"` when the user explicitly needs to see the output.

## Tool Gotchas

### `pass` in shell
- **Do NOT nest `$(pass show <name>)` inside heredoc or `export TOKEN=*** lines** — bash throws syntax error. Write token to temp file first, read it, delete temp file.
- Simple `export X="$(pass show ...)"` on its own line is fine.

### Pipe into Python heredoc
- `node ... | python3 - <<'PY'` frequently arrives **empty/garbled**. Write output to temp file, parse in separate step.

### `gh` (and similar CLIs) with multi-line markdown bodies
- Don't pass multi-line markdown via `--body "..."` — bash interprets backticks as command substitution, even inside double quotes. Symptoms: PR is created but body is mangled, with `cmd: command not found` lines wherever backticks were.
- **File-based fix**: write the body to a temp file, then either:
  - `gh pr create --body-file /tmp/body.md` (works for `gh pr edit` too), or
  - `jq -Rs '{body: .}' /tmp/body.md | gh api repos/owner/repo/pulls/N --method PATCH --input -` (REST API patch, robust to flag renames)
- **General rule**: any CLI flag value that contains backticks, dollar signs, or shell metacharacters should go through a file, not an inline argument. See `.learnings/LEARNINGS.md` → LRN-20260827-001.

### Nextcloud Deck
- Read cards with `cards list --board <id>` (not `boards get`).
- Use the CLI tool for mutations; direct API PUT fails with 401.
- See `docs/deck-methodology.md` for details.

### Nextcloud Files
- Use `files get` (WebDAV). `data.content` is a string — extract byte-safely. No vision model; ask Ken for image descriptions.

### openclaw-nextcloud Tasks
- **Use `tasks complete --uid <uid>`**, NOT `tasks edit --status COMPLETED` (the `--status` option is silently ignored).
- Completed tasks disappear from `tasks list` by design (CalDAV omits them).
- ⚠️ `tasks list` hides web-app tasks lacking `STATUS` property (v0.18.1 omits it). Fix: mark Complete, then un-tick to write `STATUS:NEEDS-ACTION`.

### Hostinger Mail (check_email.py)
- **GPG keyring auto-locks after 24h** — `check_email.py` pre-checks with `pass show test/secret`, exits early (code 1) if locked. Cron runs every 2h, so failures after the lock window masquerade as model/cron/server issues. Unlock GPG, then re-run.
- **Cron model config**: Do NOT hardcode `model`/`fallbacks` in cron job payloads. Jobs inherit `agents.defaults.model` (primary + fallback chain) from `openclaw.json`. Model IDs must be fully qualified `provider/company/model` (e.g., `openrouter/poolside/laguna-s-2.1:free`) — unprefixed forms fail with "Unknown model" and silently burn the run's fallback budget. Fixed 2026-08-25 after memory-promote-scan failures; see `.learnings/LEARNINGS.md` LRN-20260825-002.
- **Troubleshooting check-email failures**:
  | Symptom in cron log | Likely cause | Action |
  |---|---|---|
  | Exit code 1, "GPG keyring is locked" | GPG auto-lock after 24h | Unlock GPG keyring manually |
  | Exit code 1, Mail CLI auth error | GPG pre-check missing or `pass` misconfigured | Verify `check_gpg_unlocked()` exists and `pass` works |
  | Exit code 0, "No new emails" | Normal operation | No action |
  | Exit code 0, "Failed to fetch messages" | Mail CLI venv/python issue or script missing | Check venv, script path, Python interpreter |
  | Model error in isolated session logs | Primary model unavailable | Check `payload.fallbacks` in cron job config |
  | Cron job not firing at all | Scheduler issue | Run `openclaw cron status` and `cron list` |

### ClawHub / Skill updates
- Before `clawhub update`: check `SKILL_MODIFICATIONS.md` for local patches — `--force` overwrites them.
- Prefer upstreaming generalizable patches via `kens-agents` fork+PR.
- **openclaw-nextcloud v0.4.2**: All Content-Type fixes included upstream; uninstall old patched version and reinstall cleanly.

### Deck Date Sync
- Skill: `skills/deck-date-sync/SKILL.md` (local). GitHub is source of truth; confirm before updating.
- Projects board id: 3.
- PATs: `github-pat-*` (read-only, managed per-project).
- If disabled, check `skills.entries.deck-date-sync.enabled`.

### ClawHub scoped installation
- `openclaw skills install @owner/<slug>` installs to `skills/<slug>/` (strips prefix — NOT scoped)
- `clawhub install @owner/<slug>` installs to `skills/@owner/<slug>/` (properly scoped)
- Always use `clawhub install` for scoped installs. See `.learnings/LEARNINGS.md` → LRN-20260807-004.

## Dev Workspace & Testing

- **Root:** `~/Agents/<project>/`. Port 1337 only. See `docs/dev-workspace.md` for full setup.
- **Browser:** `browser start` first, then `open`. Never use `browser open` as first step.
- **Ad-Block Plus:** Ken installed Ad-Block Plus extension in Chromium browser (14:01 EDT). May interfere with CORS, cookie, or header testing — disable extension when accurate results needed.

## Git / GitHub

- Fork+PR workflow only — never push to `kendawson-online`. See `docs/github-workflow.md`.
- Workspace git identity: `Ken's Agents <agents@kendawson.cloud>`.
- When GitHub account email settings change, update `git config user.email` in all local repos to match. The `gh` CLI uses the system git config for commit authorship.

## Backup Procedures

- **USB:** `scripts/backup/usb/openclaw_backup.py` (defaults to `--dry-run`). See `scripts/backup/usb/README.md`.
- **GitHub:** hourly cron auto-commits+pushes. Silent unless it fails. See `scripts/backup/github/README.md`.

## Hostinger

All Hostinger tooling is consolidated into a self-contained skill:
`skills/hostinger/`. To check email, list domains, register WHOIS profiles,
manage DNS, or securely transfer files, use the **hostinger skill** — it maps
intent to action and dispatches to the appropriate scripts automatically.

- See `skills/hostinger/SKILL.md` for full tool inventory and usage.
- **Host:** `212.85.28.142`, Port: `65002`, User: `u910342463`
- **Boundaries:** Only access the directory of the site we're working on.
- **Auth:** `pass show hostinger-api-token-email` for mail; `pass show hostinger-api-token` for MCP server. Never confuse the two.
- **Safety:** 3-retry send cap, 15-min duplicate cooldown, mandatory signature (enforced in the skill's mail CLI).
- **GPG keyring check:** `check_email.py` pre-checks GPG unlock status via `pass show test/secret` before attempting mail access. If the keyring is locked (auto-locks after 24h), the script exits early with `GPG keyring is locked. Email check couldn't proceed.` and exit code 1, rather than failing with a cryptic mail-CLI auth error.

## MCP Servers

- **Cloudflare**: Registered as `cloudflare` (API) + `cloudflare-docs` (docs lookup). Read freely; changes require explicit approval.
- **Hostinger**: Registered as `hostinger-api` (268 tools via stdio). Token separation is CRITICAL — `hostinger-api-token` (full-access) vs `hostinger-api-token-email` (mailbox-scoped).
- **Laravel Boost**: Installed in `~/Agents/pmserve`. See `docs/laravel-boost.md` for details.

## Credentials

See `docs/credentials.md` for the full pass entry table and GPG unlock notes.

## Scripts layout

See `scripts/README.md` for the full index.

## Python Formatting Toolchain

Global tools via `uv tool install`: `black` (formatter), `ruff` (linter), `libcst` (future, semantic edits). See `docs/python-formatting-toolchain.md` for details.

## Related

- [Agent workspace](/concepts/agent-workspace)
