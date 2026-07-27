# TOOLS.md - Local Notes

Environment-specific how-tos, gotchas, and configuration. No speculation — only verified truth about how things work in this setup.

---

## OpenClaw Memory Search

- `memory_search` uses a **local embedding model** (`nomic-embed-text-v1.5.Q5_K_M.gguf` via `node-llama-cpp`). No OpenAI API key needed.
- If the index becomes incompatible (model/provider change), rebuild with: `openclaw memory status --index --agent main`
- The index was previously built with `ollama/gemma4:cloud` embeddings, which broke when the chat model switched. Fixed 2026-07-26 by switching to a dedicated local embedding model.
- For quick lookups, `grep`/`read` on files still works as a fallback.

## OpenClaw Cron Gotchas

- **`trigger.script` is CODE-evaluated, NOT a shell command.** Do NOT put shell one-liners (with `&&`, `.`, pipes) in it — they throw `SyntaxError`. Fix: set `trigger: null` and put the run instruction in `payload.message` (an agentTurn payload). See `.learnings/ERRORS.md` ERR-20260718-003.
- Cron `schedule` (`kind: cron`, `expr`, `tz`) runs purely on schedule; no `trigger` needed for time-based jobs.

## Tool Gotchas

### Reading secrets from `pass` in shell
- **Do NOT nest `$(pass show <name>)` inside a line that also has a heredoc (`<<'PY'`) or `export TOKEN=$(...)`** — bash throws `syntax error near unexpected token ')'`. Fix: write token to a temp file, then read it:
  ```bash
  pass show github-pat-kendawson-online > /tmp/ghtoken.txt 2>/dev/null
  TOKEN=$(cat /tmp/ghtoken.txt | tr -d '\n')
  rm -f /tmp/ghtoken.txt
  ```
- Simple `export X="$(pass show ...)"` on its own line is fine (no heredoc).

### Do NOT pipe command stdout into a `python3` heredoc
- `node ... | python3 - <<'PY'` frequently arrives **empty/garbled** → `JSONDecodeError`. Write producer output to temp file, parse in separate step:
  ```bash
  node scripts/nextcloud.js files list --path "/Dev" > /tmp/nc/list.json
  python3 -c 'import json; d=json.load(open("/tmp/nc/list.json")); print([i["name"] for i in d["data"]])'
  ```

### Fetching a FILE from Nextcloud (openclaw-nextcloud skill)
- Use `files get` — WebDAV under the hood. Run from `skills/openclaw-nextcloud/` with `NEXTCLOUD_URL/USER/TOKEN` exported from `pass`.
- Response: `{"data": {"content": <str-of-bytes>, ...}}` — bytes are a STRING inside `data.content`. Extract byte-safely:
  ```bash
  node scripts/nextcloud.js files get --path "/Dev/<file>" > /tmp/nc/raw.json
  python3 - <<'PY'
  import json
  obj=json.loads(open('/tmp/nc/raw.json','rb').read().decode('utf-8'))
  open('/tmp/nc/out.jpg','wb').write(obj["data"]["content"].encode('utf-8'))
  PY
  ```
- **No vision/image model configured** — ask Ken for descriptions of downloaded images.

### Reading Nextcloud **Deck** data
- **Read cards with `cards list --board <id>`, NOT `boards get`.** `boards get` returns false-empty stacks (0 cards). `cards list` returns all cards with descriptions.
- Enumerate boards: `boards list`; read structure: `boards get`; read cards: `cards list --board <id>`.
- Before concluding a board is empty, re-check with `cards list`.
- Projects board = id 3; To Do List board = id 9.

### Editing / creating Deck cards — gotchas
- **`cards edit` REQUIRES `--stack <id>`** even when only changing `--description`. Get stackId from `cards list --board N` first.
- **Never inline multi-line descriptions in exec** (shell quoting breaks). Write to temp file, then pass via `$(cat /tmp/file)`.
- **Direct API `PUT .../cards/<id>` fails with 401 CORS/auth** — raw Basic auth via Python urllib is rejected. Always use the CLI tool (`node scripts/nextcloud.js cards edit`) for mutations; it handle auth, CORS, and payload correctly.
- **Direct API also needs the FULL card object** — bare `{description}` patch returns 400. So even if auth worked, you'd still need GET→swap→PUT.
- **Card COLOR**: CLI has no `--color` flag, but API accepts `color` on PUT (6-char hex WITHOUT `#`). Colors are COSMETIC ONLY — no status meaning.
- **No `scripts/nextcloud-env.sh` convenience script** — set env vars from `pass` manually each time.
- **Deck DELETE bug**: `nextcloud.js` used `this._headers` (no Content-Type) for all Deck DELETE operations (boards, stacks, cards, labels). Nextcloud returns 403 Forbidden. Fixed: all 4 DELETE calls now use `this._jsonHeaders` (includes Content-Type: application/json). Verified working via direct curl with correct headers.

## Browser (managed Chromium)
- **Open a local page:** `browser start` FIRST, then `open` with `profile="openclaw"`, then `act`/`snapshot`.
- **Do NOT** use `browser open` as first step — fails without running Chrome (`Could not connect to Chrome`).
- **Dev server:** launch with exec `background: true`. Inline `nohup ... &` gets SIGTERM'd before it binds.
- **Verify hover/focus CSS:** read matched stylesheet rule (`document.styleSheets[...].cssRules`), NOT `getComputedStyle().opacity` — automation cursor leaves element hovered.

## Git / GitHub

### Pushing to `kens-agents` repos (email privacy)
- GitHub rejects pushes if author/committer email isn't verified on the account. Fix: use noreply address `94186770+kens-agents@users.noreply.github.com`:
  ```bash
  NOREPLY="94186770+kens-agents@users.noreply.github.com"
  GIT_AUTHOR_NAME="Ken's Agents" GIT_AUTHOR_EMAIL="$NOREPLY" \
  GIT_COMMITTER_NAME="Ken's Agents" GIT_COMMITTER_EMAIL="$NOREPLY" \
  git commit --amend --no-edit
  git push origin master
  ```
- **Workspace git identity** is permanently set to noreply. Future pushes just work. The above is only needed for OTHER repos (e.g. `~/Agents/<project>` clones).

### Agent→Ken Code Workflow (CANONICAL)

1. **Source of truth:** Ken's `kendawson-online/<project>`. Agent's `kens-agents/<project>` is a **fork** — not independent.
2. **Start:** sync fork's `main` from Ken's repo (`gh repo sync`), branch off it (`feat/...` or `test/...`).
3. **Local work:** use `~/Agents/<project>/`. Self-inspect: dev server on :1337, browser console, verify diff.
4. **Commit + push:** commit to branch, push to `kens-agents/<project>`. **Never push to `kendawson-online`.**
5. **Open PR:** `gh pr create --repo kendawson-online/<project> --head kens-agents:<branch> --base main`. Include description + link Deck card.
6. **Notify Ken:** post PR comment **@mentioning** `@kendawson-online` (formal review request doesn't work — owner can't review own repo).
7. **Ken's deploy philosophy:** code lives in GitHub; website deployed FROM it. Exception: jesusprayer.net is git-auto-deploy (never FTP).
8. **Ken reviews + merges.** Agent never merges into `kendawson-online`.
9. **After merge:** sync fork's `main` from Ken's repo before next work.

## npm audit fix Safety

- **`npm audit fix --force` can trigger SemVer-major upgrades that silently break builds** — the `--force` flag allows npm to upgrade across major version boundaries.
- Always check the output for "SemVer major" upgrade notices.
- Immediately run `npm run build` and `npm test` after any audit fix.
- Read the changelog/migration docs for any major-version packages that were upgraded.
- Example: `rollup-plugin-copy` 0.x → 2.0.1 changed the `targets` config API from `{ src, dest }` arrays to `{ from: to }` objects, silently breaking the build.

## File Deletion Safety

- **Before deleting any file, search ALL config files for aliases or references to it.** A file can be "unused" by source code but critical for build/test config.
- Run:
  ```bash
  grep -rn "path/to/file" *.config.js *.config.ts *.json .dockerignore .gitignore --exclude-dir=node_modules
  ```
- This catches aliases (vitest, webpack, rollup, tsconfig), Dockerfile COPY targets, and gitignore references.
- Example: deleted `src/mocks/swiper-mock.js` as "dead code", but `vitest.config.js` aliased `swiper` to that exact path — broke 5 test files.

## Local Development Workspace

- **Root:** `/home/ken/Agents/` — local coding projects. NOT a git repo itself. Lives OUTSIDE `~/.openclaw/workspace`.
- **Structure:** each project is its own subfolder (`~/Agents/<project>/`).
- **Package manager:** Ken uses **npm** (not npx/pnpm). Prefer `npm` commands.
- **Version control:** when ready to ship, `git init` inside subfolder, push to `kens-agents/<project>` on GitHub. NEVER push to `kendawson-online` or the 4 orgs.
- **⚠️ Remote guard:** clones of Ken's repos have `origin` pointing at `kendawson-online`. NEVER push to that origin — always push to a `kens-agents` remote. Confirm target before pushing.

### Local Dev Server — port 1337 only
- Nextcloud on port 80 — never bind to 80. Use **port 1337**.

**For browser automation testing (preferred):**
- **Apache2 test vhost** at `/var/www/html` (port 1337): production-like MIME types, CORS headers, proper HTTP response handling. Copy/symlink project files here for browser control testing. Also **port-forwarded in the router** — accessible from other devices on the network by IP address. Python/PHP dev servers don't support this.
- Source of truth is always `~/Agents/<project>/`. Copy/rsync project files to `/var/www/html/` for serving — never edit or work directly from that directory.
- **Cleanup rule:** after testing is done and code is checked in, remove all project files from `/var/www/html/`. Leave only `apache.default.index.html.bak` (the default Apache landing page backup). If unsure which files are project files vs system files, **ask before deleting**.
- Anything in `/var/www/html/` is **temporary testing data** — treat it as disposable. Never rely on it as a code store, and never let multiple copies of code accumulate there.
- Hands-off: `/var/www/nextcloud` and `/var/www/cc` (port 2112).
- Ports 80/443/8080/2112 occupied — ALWAYS use `:1337`.
- **Browser SSRF policy:** loopback URLs allowed via `browser.ssrfPolicy.allowedHostnames`. Loopback-only, NOT `dangerouslyAllowPrivateNetwork: true`.

**For quick CLI-only checks (fallback):**
- `python3 -m http.server 1337` → `http://localhost:1337` — minimal server, no MIME/CORS support. Can be run directly from `~/Agents/<project>/` for one-off `curl`/`wget` checks without needing to copy files anywhere.
- `php -S localhost:1337` — for PHP projects, quick CLI checks only.
- Run in background, give Ken URL, stop when done. Confirm before starting any listener.
- **Never use Python/PHP servers for browser automation testing** — they lack proper MIME types and CORS headers, causing false failures.

## Backup Procedures

### USB thumb drive (full restore)
- Script: `scripts/backup/usb/openclaw_backup.py`. Manifest: `scripts/backup/usb/backup-manifest.json`.
- Archives to `<drive>/openclaw-backups/openclaw-backup-<ts>.tar.gz`. Encrypted config: `home/ken/.openclaw/openclaw.json.gpg`.
- **Log file:** `scripts/backup/usb/backup_log.jsonl` (JSON Lines, append-only). Check backup status/history by reading this file — do NOT re-scan the USB drive manually.
- **NEVER hand-roll rsync/cp/mv to/from stick** — always use the script.
- **NEVER move/delete files on the stick without explicit ask.** Report stray files and wait.
- Restore: untar `workspace/` → `gpg -d openclaw.json.gpg > ~/.openclaw/openclaw.json` → restore `pass` store + `startup-gpg.sh`.
- Eject: `udisksctl unmount -b /dev/sdb1 && udisksctl power-off -b /dev/sdb1`.

### GitHub backup (offsite, no secrets)
- Repo: `kens-agents/openclaw-workspace` (private). Hourly cron (`hourly-github-backup`, :05) auto-commits+pushes. Silent unless it fails.
- On request: `git add -A && git commit -m "..." && git push origin master`. No PRs.

## Hostinger Mail API (Agentic Mail)

- **CLI wrapper**: `scripts/hostinger/email-api/hostinger_mail.py` — same pattern as `scripts/nextcloud.js`. All commands output JSON.
- **Mailbox**: `agents@kendawson.cloud` (resource ID: `AC4ff97111c6451fcbe67f2be5d228`). Agent's own mailbox.
- **Auth**: `pass show hostinger-api-token-email` (NOT `hostinger-api-token` — that's for the general MCP).
- **Run with venv**: `.venv/bin/python3 hostinger_mail.py <command>` from `scripts/hostinger/email-api/`.
- **Hostinger namespace**: all subfolders use `INBOX.` prefix (INBOX, INBOX.Sent, INBOX.Trash, INBOX.Junk, INBOX.Drafts).
- **Safety**: send cap = 3 attempts max per email. Delete is PERMANENT — always move to `INBOX.Trash` first. Confirm before sending/deleting/moving many messages.
- **Signature**: every outgoing message MUST append `signature.txt` (gives humans contact path: `help@kendawson.online`). `--no-signature` for machine-to-machine only.
- **Duplicate cooldown**: same message (same recipients + subject) blocked within 15 minutes. Prevents blast loops.
- **Diagnostic**: `test_api.py` in same directory — prints raw API responses.

### Himalaya (deprecated for this mailbox)
- No longer the agent's primary email tool. Config preserved at `~/.config/himalaya/config.toml` for future repurposing (e.g. Gmail). Do not delete it.

## Hostinger Official MCP Server — LIVE

- **Official Hostinger API MCP server**, registered as `hostinger-api` via `openclaw mcp add ... --transport stdio`. 268 tools covering domains, DNS, hosting, VPS, billing, mail provisioning, WordPress, ecommerce.
- **Install:** `npm install -g hostinger-api-mcp --prefix ~/.npm-global`. Binary: `hostinger-api-mcp`.
- **Env:** `HOSTINGER_API_TOKEN` set in openclaw.json (from `pass show hostinger-api-token`). OAuth bypassed when token present.
- **Tool name format:** `hostinger-api__<category>_<method>V1` (auto-truncated). E.g. `hostinger-api__domains_getDomainDetailsV1`.
- **Scope:** include filter exposes only domains, DNS, hosting (website info), mail provisioning, billing catalog. 268 is too many for context — only include what we need.
- **Three-layer Hostinger API:** General (domains/DNS/hosting/VPS/billing) → MCP; Mail Provisioning (mailbox CRUD/tokens) → MCP `mail_*` tools; Agentic Mail (read/send/search/move/delete) → CLI wrapper. Do NOT confuse these layers.
- **Token separation:** `hostinger-api-token` (full-access, MCP) vs `hostinger-api-token-email` (mailbox-scoped, Agentic Mail). NEVER confuse them.
- **Live domains:** kendawson.cloud, freetv.today, solacenetwork.org, kendawson.online, em3k.org, jesusprayer.net (expire 2027–2028).

### Previous custom MCP server (deprecated)
- Old code at `scripts/old-mcp-code/` — archived by Ken, not re-registerable. Cloudflare gotcha documented in `.learnings/`.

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
See `scripts/README.md` for full index. Key entries:
- `scripts/backup/usb/` — USB thumb drive backup
- `scripts/backup/github/` — hourly GitHub brain-repo sync
- `scripts/hostinger/` — Hostinger tools (MCP server + Agentic Mail CLI)
- `scripts/hostinger/email-api/` — Agentic Mail CLI wrapper + SDK
- `scripts/backup/packages.txt` — npm/Python package versions for disaster recovery

## Related

- [Agent workspace](/concepts/agent-workspace)
