# TOOLS.md - Local Notes

Environment-specific how-tos, gotchas, and configuration. No speculation — only verified truth about how things work in this setup. Detailed guides live in `docs/` and subfolder READMEs; this file is compact pointers + rules.

---

## Shell Multi-Line Text — `format` tool

- **Command:** `format /tmp/desc.md` (installed at `/usr/local/bin/format`)
- **Source:** `scripts/text-formatter/format.py` — after editing, recopy: `sudo cp scripts/text-formatter/format.py /usr/local/bin/format`
- **Usage:** always wrap in double quotes: `--description "$(format /tmp/desc.md)"`
- **Full docs:** `docs/format-tool.md`

## Shell Utilities — `jq`

- **Purpose:** Process JSON inputs, apply a filter, produce JSON output on stdout.
- **Availability:** Installed system-wide (`jq`).
- **Usage:** Use for JSON inspection/transformation instead of Python one-liners:
  ```bash
  jq '.key' file.json
  echo '{"fallbacks":["a","b"]}' | jq '.fallbacks | .[]'
  ```
- Prefer `jq` over ad-hoc `python3 -c` for simple JSON parsing — avoids heredoc pipe garbling issues (see below).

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

### Nextcloud Deck
- Read cards with `cards list --board <id>` (not `boards get`).
- Use the CLI tool for mutations; direct API PUT fails with 401.
- See `docs/deck-methodology.md` for details.

### Nextcloud Files
- Use `files get` (WebDAV). `data.content` is a string — extract byte-safely. No vision model; ask Ken for image descriptions.

### openclaw-nextcloud Tasks
- **Use `tasks complete --uid <uid>`**, NOT `tasks edit --status COMPLETED` (the `--status` option is silently ignored).
- Completed tasks disappear from `tasks list` by design (CalDAV query filters them out).
- ⚠️ `tasks list` hides web-app tasks lacking an explicit `STATUS` property (v0.18.1 omits it). Workaround: mark Complete then un-tick Complete to write `STATUS:NEEDS-ACTION`.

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
- Workspace git identity: `Ken's Agents <94186770+kens-agents@users.noreply.github.com>`.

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

## MCP Servers

- **Cloudflare**: Registered as `cloudflare` (API) + `cloudflare-docs` (docs lookup). Read freely; changes require explicit approval.
- **Hostinger**: Registered as `hostinger-api` (268 tools via stdio). Token separation is CRITICAL — `hostinger-api-token` (full-access) vs `hostinger-api-token-email` (mailbox-scoped).
- **Laravel Boost**: Installed in `~/Agents/pmserve`. See `docs/laravel-boost.md` for details.

## Credentials

See `docs/credentials.md` for the full pass entry table and GPG unlock notes.

## Scripts layout

See `scripts/README.md` for the full index.

## Python Formatting Toolchain (Added 2026-08-09)

Global Python formatting/linting tools installed via `uv tool install`:
- **`black`** — Opinionated formatter (like Prettier for Python). Zero-config, deterministic.
- **`ruff`** — Fast linter (Rust-based, replaces flake8/isort/pyupgrade). Auto-fixes many issues.
- **`libcst`** (future) — Concrete Syntax Tree editor for semantic edits that preserve formatting/comments. Install: `uv tool install libcst`.

**Shared config:** `~/.openclaw/workspace/pyproject.toml` (line-length=88, Python 3.13, ruff select=["E","F","I","UP","B","C4","SIM","PTH"])

**Workflow for patch failures / surgical edits:**
1. If `apply_patch` fails on a Python file → run `black <file>` first to normalize indentation
2. For surgical edits (add to list, rename function) → use `libcst` script instead of `apply_patch` or full rewrite
3. For new skills → copy `[tool.black]` / `[tool.ruff]` sections from workspace `pyproject.toml`

**One-time normalization done 2026-08-09:** 13 files reformatted (commit `82fe736`), 44 issues auto-fixed by ruff.

## Related

- [Agent workspace](/concepts/agent-workspace)
