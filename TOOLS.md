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
- Fallback: `grep`/`read` on files works when semantic search is unavailable.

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
- **Skill:** `skills/deck-date-sync/SKILL.md` — local skill (not from ClawHub). Compares GitHub repo `updated_at` dates with Deck card "Last updated" text and updates stale cards.
- **GitHub is source of truth.** Only update Deck when GitHub is newer. Never update if Deck is newer or equal.
- **"Last updated" = CODE commits only.** Tooling, plumbing, CI, docs, agent workflow changes don't count.
- **Always confirm before updating.** Show comparison table, wait for user approval.
- **Projects board:** id 3. Use `cards list --board 3` (same gotcha as Deck above).
- **5 GitHub PATs:** `github-pat-kendawson-online`, `github-pat-freetv-today`, `github-pat-edumatic3k`, `github-pat-swatchtime`, `github-pat-solacenetwork` (all read-only).
- **Org slugs differ from display names:** `edumatic3k` (not "em3k"), `solacenetwork` (not "SOLACE-Network").
- **Card-to-repo mapping is not always 1:1.** Some cards reference multiple repos (e.g. FreeTV Today → freetv-server + freetv-viewer). Use the most recently updated repo's date.
- **Was disabled in `openclaw.json`.** If it shows as disabled again, check `skills.entries.deck-date-sync.enabled` in config.

## Dev Workspace & Testing

- **Root:** `~/Agents/<project>/`. Port 1337 only. See `docs/dev-workspace.md` for full setup.
- **Apache2 vhost** (`/var/www/html:1337`) for browser testing — copy project files there, clean up after. Source of truth stays in `~/Agents/`.
- **Browser:** `browser start` first, then `open`. Never use `browser open` as first step.

## Git / GitHub

- **Fork+PR workflow** — never push to `kendawson-online`. See `docs/github-workflow.md` for full canonical workflow.
- **Workspace git identity:** `Ken's Agents <94186770+kens-agents@users.noreply.github.com>` (permanent).
- **npm audit fix --force** can break builds across SemVer major upgrades (e.g. `rollup-plugin-copy` v2 API change). Always check output + run build + test after. See `docs/github-workflow.md`.
- **File deletion:** grep all config files for aliases/refs before deleting (e.g. check `vitest.config.js` for path aliases). See `docs/github-workflow.md`.

## Backup Procedures

- **USB:** `scripts/backup/usb/openclaw_backup.py`. Defaults to `--dry-run`. NEVER hand-roll file ops to/from stick. See `scripts/backup/usb/README.md`.
- **GitHub:** hourly cron auto-commits+pushes. Silent unless it fails. See `scripts/backup/github/README.md`.

## Hostinger Shared Hosting SSH

- **SSH:** `scripts/ssh_hostinger.py <command>` — runs a command on the Hostinger shared server via pexpect SSH (password from `pass show hostinger-ssh-pass`).
- **SCP:** `scripts/scp_hostinger.py to <local> <remote>` or `scp_hostinger.py from <remote> <local>` — file transfer via pexpect SCP.
- **Host:** `212.85.28.142`, **Port:** `65002`, **User:** `u910342463`
- **Boundaries:** Only access the directory of the site we're working on (e.g., `~/domains/pm.kendawson.cloud/public_html/`). Do not probe server resources, write to `/tmp`, or access anything outside the user directory. See MEMORY.md → Hostinger Shared Hosting — SSH Boundaries.

## Hostinger Mail API (Agentic Mail)

- **CLI:** `scripts/hostinger/email-api/hostinger_mail.py` (run with venv Python from that directory)
- **Mailbox:** `agents@kendawson.cloud`. Public alias: `bert@kendawson.cloud`
- **Auth:** `pass show hostinger-api-token-email` (NOT `hostinger-api-token`)
- **Safety:** 3-retry send cap, 15-min duplicate cooldown, mandatory signature (`signature.txt`). See `scripts/hostinger/email-api/README.md`.

## Laravel Boost MCP Server

- Installed in `~/Agents/pmserve` via `composer require laravel/boost --dev`.
- Registered in `openclaw.json` as `laravel-boost` (stdio transport).
- 9 tools: `application-info`, `browser-logs`, `database-connections`, `database-query`, `database-schema`, `get-absolute-url`, `last-error`, `read-log-entries`, `search-docs`.
- **Key tools:**
  - `database-schema` — inspect table structure before writing migrations or models.
  - `database-query` — read-only SQL queries; use instead of raw tinker.
  - `search-docs` — version-specific Laravel/package docs; always use before code changes. Pass `packages` array to scope results.
- **Usage:** `php artisan boost:mcp` starts the server; OpenClaw gateway auto-manages it via `openclaw.json`.
- **AGENTS.md:** Boost installed a project-specific `~/Agents/pmserve/AGENTS.md` with Laravel conventions (Inertia/Vue, Fortify, Sanctum, Pest, Pint, Wayfinder, TailwindCSS). This is separate from the OpenClaw workspace `AGENTS.md`.
- **Two frontends, two stacks:**
  - `~/Agents/pmserve` — Laravel backend dashboard/pages use **Vue + Inertia**. The Boost MCP, `inertia-vue-development` skill, and Laravel conventions all apply when working on this app.
  - `~/Agents/pushupman` — Pushup Manager SPA uses **Preact**. Laravel/Vue skills and conventions do not apply to frontend design. The Boost MCP may still be useful for querying Laravel routes or searching API docs when debugging SPA↔API interaction, but not for building the SPA itself.
- **Boost skills:** 6 available (`fortify-development`, `inertia-vue-development`, `laravel-best-practices`, `pest-testing`, `tailwindcss-development`, `wayfinder-development`). All apply when working on pmserve; none apply when working on pushupman frontend.

## Tools & Operations

- **Use `edit` for scattered changes:** For files with multiple scattered changes, use the `edit` tool instead of `apply_patch` — `edit` matches on unique text blocks, not exact line numbers.
- **npm audit fixes:** `npm audit fix --force` can introduce SemVer-major breaking changes that silently break builds. Always rebuild and run tests after.
- **Config references before deletion:** Before deleting any file, search all config files (e.g., `vitest.config.js`, `tsconfig.json`, `rollup.config.js`) for aliases or references to it.
- **Timer cleanup:** Always track `setTimeout`/`setInterval` handles and clear them in cleanup — leaked timers crash after environment teardown.
- **Shell quoting for multi-line content:** Shell quoting breaks multi-line markdown content passed as CLI arguments. Use file-based input (`format` tool) instead.
- **SDK field discovery:** Use a diagnostic script to discover actual field names before assuming when building a CLI wrapper against an unfamiliar SDK.

## Hostinger MCP Server

- Registered as `hostinger-api`. 268 tools via stdio transport. See `docs/hostinger-api.md` for architecture and token separation.
- **Token separation (CRITICAL):** `hostinger-api-token` = full-access (MCP), `hostinger-api-token-email` = mailbox-scoped (Agentic Mail). NEVER confuse.

## Pass Credential Entries

All credentials in Linux `pass`. Refreshed 2026-07-16.

| Entry | Purpose |
|-------|---------|
| `brave-search-api-key` | Brave search API |
| `email-pass` | Password for agents@kendawson.cloud |
| `email-user` | Username (agents@kendawson.cloud) |
| `github-pass` | GitHub personal account PAT |
| `github-url` | GitHub base URL |
| `github-user` | GitHub username |
| `nextcloud-token` | Nextcloud app password |
| `nextcloud-url` | Nextcloud URL |
| `nextcloud-user` | Nextcloud username |
| `telegram-bot` | Telegram bot token |
| `telegram-id` | Telegram user ID |
| `openclaw-auth-token` | OpenClaw auth token |
| `hostinger-api-token` | Hostinger API (full-access, MCP) |
| `hostinger-api-token-email` | Hostinger Agentic Mail API (scoped to mailbox) |
| `test/secret` | Testing/verification |

**GPG unlock:** GPG agent may time out. Ken must re-unlock via `~/bin/startup-gpg.sh`. If `pass show` fails with a GPG prompt, flag it rather than retrying blindly.

## Scripts layout

See `scripts/README.md` for full index.

## Related

- [Agent workspace](/concepts/agent-workspace)
