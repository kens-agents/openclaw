# TOOLS.md - Local Notes

Environment-specific how-tos, gotchas, and configuration. No speculation — only verified truth about how things work in this setup. Detailed guides live in `docs/` and subfolder READMEs; this file is compact pointers + rules.

---

## Shell Multi-Line Text — `format` tool

- **Command:** `format /tmp/desc.md` (installed at `/usr/local/bin/format`)
- **Source:** `scripts/text-formatter/format.py` — after editing, recopy: `sudo cp scripts/text-formatter/format.py /usr/local/bin/format`
- **Usage:** always wrap in double quotes: `--description "$(format /tmp/desc.md)"`
- **Full docs:** `docs/format-tool.md`

## OpenClaw Memory Search

Uses local embedding model (`nomic-embed-text-v1.5.Q5_K_M.gguf`); no external API key needed. See `docs/memory/memory-search.md` for rebuild/promotion commands and `docs/memory/promotion-workflow.md` for the dreaming/promotion pipeline.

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
- Read cards with `cards list --board <id>` (not `boards get`).
- Use `format` for multi-line descriptions: `--description "$(format /tmp/desc.md)"`.
- Use the CLI tool for mutations; direct API PUT fails with 401.
- See `docs/deck-methodology.md` for details.

### Nextcloud Files
- Use `files get` (WebDAV). `data.content` is a string — extract byte-safely. No vision model; ask Ken for image descriptions.

### Nextcloud Tasks (CalDAV)
- ⚠️ **Known bug:** `tasks list` hides tasks created via the Nextcloud **Tasks web app** that lack an explicit `STATUS` property. The skill's CalDAV `calendar-query` uses a `<c:prop-filter name="STATUS"><c:text-match negate-condition="yes">COMPLETED</c:text-match</c:prop-filter>`, which (per RFC 4791 §3.6.4) only matches VTODOs where `STATUS` **exists** — so web app v0.18.1 todos that omit `STATUS` (implicit `NEEDS-ACTION`) are dropped, even though they exist server-side and appear in the web UI.
  - Agent-created tasks (`tasks create`) always write `STATUS:NEEDS-ACTION`, so they're visible. Android-app tasks also include `STATUS:NEEDS-ACTION`.
  - Raw CalDAV ground truth (Depth:1 PROPFIND, no status filter) on `…/remote.php/dav/calendars/<user>/to-do-list/` returns every VTODO including the hidden ones. Fix upstream: `keithvassallomt/openclaw-nextcloud#14`.
- **Workaround (until fixed):** give the task an explicit `STATUS:NEEDS-ACTION`. In the Nextcloud Tasks web app, open the task → tick Complete → immediately un-tick it; that round-trip writes `STATUS:NEEDS-ACTION`. The task then appears in `tasks list`. The agent can also inject it via a raw CalDAV `PUT` (UID preserved, guarded by `If-Match` etag). See `skills/@keithvassallomt/openclaw-nextcloud/scripts/nextcloud.js` `getTodos`.

### ClawHub / Skill updates
- Before `clawhub update <skill>`: check `skills/<skill>/SKILL_MODIFICATIONS.md` for documented local patches (some installs patch the bundle). A local patch makes `clawhub update` fail with "local changes (no match)" until `--force` is used — and `--force` **overwrites** the patch.
- Non-destructive version check: `clawhub inspect <skill> --version <v> --file index.js` fetches the target source (<=200KB) without touching the installed skill — compare filters/behavior before deciding to update.
- **Prefer upstreaming generalizable patches.** For third-party skills, fork the author's repo to `kens-agents`, fix in `~/Agents/<repo>/`, rebuild the bundle if present, and open a PR. Once merged and released, uninstall the old local version and reinstall cleanly from ClawHub.
- **openclaw-nextcloud (as of v0.4.2):** Installed via `clawhub install @keithvassallomt/openclaw-nextcloud` to `skills/@keithvassallomt/openclaw-nextcloud/`. All Content-Type fixes (deleteBoard, deleteStack, deleteCard, deleteLabel, deleteComment) are included in upstream v0.4.2, making the local `SKILL_MODIFICATIONS.md` patch unnecessary. The old patched v0.3.1 has been uninstalled and the local working copy/fork removed.

### Deck Date Sync
- Skill: `skills/deck-date-sync/SKILL.md` (local). GitHub is source of truth; confirm before updating.
- Projects board id: 3.
- PATs: `github-pat-kendawson-online`, `github-pat-freetv-today`, `github-pat-edumatic3k`, `github-pat-swatchtime`, `github-pat-solacenetwork` (read-only).
- Org slugs: `edumatic3k`, `solacenetwork`.
- If disabled, check `skills.entries.deck-date-sync.enabled`.

## Dev Workspace & Testing

- **Root:** `~/Agents/<project>/`. Port 1337 only. See `docs/dev-workspace.md` for full setup.
- **Apache2 vhost** (`/var/www/html:1337`) for browser testing — copy project files there, clean up after. Source of truth stays in `~/Agents/`.
- **Browser:** `browser start` first, then `open`. Never use `browser open` as first step.

## Git / GitHub

- **Fork+PR workflow** — never push to `kendawson-online`. See `docs/github-workflow.md` for full canonical workflow.
- **Workspace git identity:** `Ken's Agents <94186770+kens-agents@users.noreply.github.com>` (permanent).
- **Verify fork before working:** Before working in a `~/Agents/<repo>` directory, confirm the remote points to a proper `kens-agents` fork (not a direct clone of the source repo). Run `gh repo view -H <repo>` (e.g. `gh repo view -H kens-agents/openclaw-time-skill`). If no fork exists on `kens-agents`, STOP and ask Ken. Do NOT proceed with a direct clone of the source repo. Safe approach: (a) create the repo on `kens-agents` if missing, (b) compare local code to upstream, (c) remove local clone and re-fork properly.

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

## Cloudflare MCP Server

- Registered as `cloudflare` (API) and `cloudflare-docs` (documentation lookup) via MCP.
- Available tools:
  - `cloudflare__docs` — search Cloudflare documentation.
  - `cloudflare__execute` — run Cloudflare API calls via the configured account.
  - `cloudflare__search` — search the Cloudflare OpenAPI spec for endpoints.
- **Read freely, change only when asked.** I can inspect resources and look up docs at any time, but I must not modify anything in Cloudflare without Ken's explicit approval. Same boundary as Hostinger SSH.

## Hostinger MCP Server

- Registered as `hostinger-api`. 268 tools via stdio transport. See `docs/hostinger-api.md` for architecture and token separation.
- **Token separation (CRITICAL):** `hostinger-api-token` = full-access (MCP), `hostinger-api-token-email` = mailbox-scoped (Agentic Mail). NEVER confuse.

## Credentials

See `docs/credentials.md` for the full pass entry table and GPG unlock notes.

## Tools & Operations

- **`gh repo fork` has no `--yes` flag.** Use `gh repo fork <author>/<repo> --clone=false` (non-interactive) and clone separately.
- **GitHub PATs are primarily read-only.** They allow reading repos, checking permissions, and opening PRs, but direct pushes to upstream repos are not permitted. Always use fork+PR workflow: create a fork under `kens-agents`, push to the fork, and open a PR back to the upstream repo.
- **Bundled skills require rebuilding after source edits.** E.g. `openclaw-nextcloud` bundles `index.js` → `scripts/nextcloud.js` with `npm run build`; commit both files.
- **Use `edit` for scattered changes:** For files with multiple scattered changes, use the `edit` tool instead of `apply_patch` — `edit` matches on unique text blocks, not exact line numbers.
- **npm audit fixes:** `npm audit fix --force` can introduce SemVer-major breaking changes that silently break builds. Always rebuild and run tests after.
- **Config references before deletion:** Before deleting any file, search all config files (e.g., `vitest.config.js`, `tsconfig.json`, `rollup.config.js`) for aliases or references to it.
- **Timer cleanup:** Always track `setTimeout`/`setInterval` handles and clear them in cleanup — leaked timers crash after environment teardown.
- **Shell quoting for multi-line content:** Shell quoting breaks multi-line markdown content passed as CLI arguments. Use file-based input (`format` tool) instead.
- **SDK field discovery:** Use a diagnostic script to discover actual field names before assuming when building a CLI wrapper against an unfamiliar SDK.
- **ClawHub scoped installation: `openclaw skills install` vs `clawhub install`.** These two tools install scoped commands differently:
  - `openclaw skills install @owner/<slug>` installs to `skills/<slug>/` (strips the owner prefix — NOT scoped)
  - `clawhub install @owner/<slug>` installs to `skills/@owner/<slug>/` (respects the owner prefix — properly scoped)
  - Even though both commands accept the same `@owner/<slug>` format and fetch the same package, only the standalone `clawhub` CLI respects the scope in the install path.
  - The ClawHub web UI install suggestion (`openclaw skills install @kens-agents/internet-time`) will NOT produce a scoped install.
  - See `.learnings/LEARNINGS.md` → LRN-20260807-004.

## Scripts layout

See `scripts/README.md` for full index.

## Related

- [Agent workspace](/concepts/agent-workspace)
