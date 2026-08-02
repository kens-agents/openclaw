# TOOLS.md - Local Notes

Environment-specific how-tos, gotchas, and configuration. No speculation — only verified truth about how things work in this setup. Detailed guides live in `docs/` and subfolder READMEs; this file is compact pointers + rules.

---

## Shell Multi-Line Text — `format` tool

- **Command:** `format /tmp/desc.md` (installed at `/usr/local/bin/format`)
- **Source:** `scripts/text-formatter/format.py` — after editing, recopy: `sudo cp scripts/text-formatter/format.py /usr/local/bin/format`
- **Usage:** always wrap in double quotes: `--description "$(format /tmp/desc.md)"`
- **Full docs:** `docs/format-tool.md`

## OpenClaw Memory Search

- Uses local embedding model (`nomic-embed-text-v1.5.Q5_K_M.gguf`). No external API key needed.
- If index breaks after model change, rebuild: `openclaw memory status --index --agent main`
- Full rebuild from scratch (e.g., switching embedding models): `openclaw memory index --force` — takes a while
- Refresh (same model, just updating) is fast — seconds
- CLI search: `openclaw memory search "query"` — searches memory from the command line
- Manual promotion: `openclaw memory promote` (preview) or `openclaw memory promote --apply` (write)
- Status: `openclaw memory status --deep` — shows dreaming config, recall store, and artifact status

### Dreaming Integration

OpenClaw's built-in **dreaming** feature (`memory-core` plugin) runs a background sweep at 3 AM daily (light → REM → deep phases) to promote short-term memories to `MEMORY.md`. Key details:

- **Delivery mode is `none`** — silent, no channel noise
- **Uses `ollama/gemma4:cloud`** as the diary subagent model (configured in `openclaw.json`)
- **Concurrent writes** are handled by `promote_to_memory.py` via file locking (`fcntl.flock` on `MEMORY.md.lock`) and re-reading `MEMORY.md` immediately before writing
- If the machine is off at 3 AM, the sweep is skipped — no catch-up replay
- Dreaming artifacts (`DREAMS.md`, `memory/.dreams/`) are created on first run
- `dreaming.model` requires `plugins.entries.memory-core.subagent.allowModelOverride: true` to override the default model

## OpenClaw Cron Gotchas

- **`trigger.script` is CODE-evaluated, NOT a shell command.** No `&&`, pipes, or `cd` in it — throws `SyntaxError`. Use `trigger: null` + `payload.message` instead. See `.learnings/ERRORS.md` ERR-20260718-003.
- **`delivery.mode: "announce"` on isolated agentTurn cron jobs posts agent thoughts to chat channels** — noisy for background maintenance tasks. Use `delivery.mode: "none"` for silent background work (memory scans, backups, cache refreshes). Only use `"announce"` when the user explicitly needs to see the output.

## Tool Gotchas

### `pass` in shell
- **Do NOT nest `$(pass show <name>)` inside heredoc or `export TOKEN=$(...)` lines** — bash throws syntax error. Write token to temp file first, read it, delete temp file.
- Simple `export X="$(pass show ...)"` on its own line is fine.

### Pipe into Python heredoc
- `node ... | python3 - <<'PY'` frequently arrives **empty/garbled**. Write output to temp file, parse in separate step.

### Nextcloud Deck
- **Read cards:** `cards list --board <id>` (NOT `boards get` — returns empty stacks). See `docs/deck-methodology.md` for full conventions.
- **Edit/create cards:** use `format` for multi-line descriptions: `--description "$(format /tmp/desc.md)"`. Double quotes required.
- **Deck DELETE patch:** `nextcloud.js` uses `_jsonHeaders` for all 4 DELETE ops (local patch for Nextcloud 34.0.2). See `skills/openclaw-nextcloud/SKILL_MODIFICATIONS.md`.
- **Direct API PUT fails with 401** — always use CLI tool for mutations.
- **No `nextcloud-env.sh`** — set env vars from `pass` manually each time.

### Nextcloud Files
- Use `files get` (WebDAV). Response bytes are a STRING in `data.content` — extract byte-safely. No vision model configured — ask Ken for image descriptions.

### Deck Date Sync
- **Skill:** `skills/deck-date-sync/SKILL.md` — local skill (not from ClawHub). GitHub is source of truth; code commits only; always confirm before updating.
- **Projects board:** id 3. Use `cards list --board 3`.
- **5 GitHub PATs:** `github-pat-kendawson-online`, `github-pat-freetv-today`, `github-pat-edumatic3k`, `github-pat-swatchtime`, `github-pat-solacenetwork` (all read-only).
- **Org slugs:** `edumatic3k` (not "em3k"), `solacenetwork` (not "SOLACE-Network").
- **Was disabled in `openclaw.json`.** If it shows as disabled again, check `skills.entries.deck-date-sync.enabled` in config.

## Dev Workspace & Testing

- **Root:** `~/Agents/<project>/`. Port 1337 only. See `docs/dev-workspace.md` for full setup.
- **Apache2 vhost** (`/var/www/html:1337`) for browser testing — copy project files there, clean up after. Source of truth stays in `~/Agents/`.
- **Browser:** `browser start` first, then `open`. Never use `browser open` as first step.

## Git / GitHub

- **Fork+PR workflow** — never push to `kendawson-online`. See `docs/github-workflow.md` for full canonical workflow.
- **Workspace git identity:** `Ken's Agents <94186770+kens-agents@users.noreply.github.com>` (permanent).

## Backup Procedures

- **USB:** `scripts/backup/usb/openclaw_backup.py`. Defaults to `--dry-run`. NEVER hand-roll file ops to/from stick. See `scripts/backup/usb/README.md`.
- **GitHub:** hourly cron auto-commits+pushes. Silent unless it fails. See `scripts/backup/github/README.md`.

## Hostinger Shared Hosting SSH

- **SSH:** `scripts/ssh_hostinger.py <command>` — pexpect SSH (password from `pass show hostinger-ssh-pass`).
- **SCP:** `scripts/scp_hostinger.py to <local> <remote>` or `scp_hostinger.py from <remote> <local>`.
- **Host:** `212.85.28.142`, **Port:** `65002`, **User:** `u910342463`
- **Boundaries:** Only access the directory of the site we're working on. See MEMORY.md → Hostinger Shared Hosting — SSH Boundaries.

## Hostinger Mail API (Agentic Mail)

- **CLI:** `scripts/hostinger/email-api/hostinger_mail.py` (run with venv Python from that directory)
- **Auth:** `pass show hostinger-api-token-email` (NOT `hostinger-api-token`)
- **Safety:** 3-retry send cap, 15-min duplicate cooldown, mandatory signature. See `scripts/hostinger/email-api/README.md`.

## Laravel Boost MCP Server

See `docs/laravel-boost.md` for full details. Key points:
- Installed in `~/Agents/pmserve`. Registered in `openclaw.json` as `laravel-boost`.
- 9 tools including `database-schema`, `database-query`, `search-docs`.
- **Two frontends, two stacks:** pmserve (Vue + Inertia) vs pushupman (Preact). Boost skills apply to pmserve only.

## Hostinger MCP Server

- Registered as `hostinger-api`. 268 tools via stdio transport. See `docs/hostinger-api.md` for architecture and token separation.
- **Token separation (CRITICAL):** `hostinger-api-token` = full-access (MCP), `hostinger-api-token-email` = mailbox-scoped (Agentic Mail). NEVER confuse.

## Credentials

See `docs/credentials.md` for the full pass entry table and GPG unlock notes.

## Tools & Operations

- **Use `edit` for scattered changes:** For files with multiple scattered changes, use the `edit` tool instead of `apply_patch` — `edit` matches on unique text blocks, not exact line numbers.
- **npm audit fixes:** `npm audit fix --force` can introduce SemVer-major breaking changes that silently break builds. Always rebuild and run tests after.
- **Config references before deletion:** Before deleting any file, search all config files (e.g., `vitest.config.js`, `tsconfig.json`, `rollup.config.js`) for aliases or references to it.
- **Timer cleanup:** Always track `setTimeout`/`setInterval` handles and clear them in cleanup — leaked timers crash after environment teardown.
- **Shell quoting for multi-line content:** Shell quoting breaks multi-line markdown content passed as CLI arguments. Use file-based input (`format` tool) instead.
- **SDK field discovery:** Use a diagnostic script to discover actual field names before assuming when building a CLI wrapper against an unfamiliar SDK.

## Scripts layout

See `scripts/README.md` for full index.

## Related

- [Agent workspace](/concepts/agent-workspace)
