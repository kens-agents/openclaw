# TOOLS.md - Local Notes

Skills define _how_ tools work. This file is for _your_ specifics — the stuff that's unique to your setup: camera names and locations, SSH hosts and aliases, preferred TTS voices, speaker/room names, device nicknames, anything environment-specific.

## Examples

```markdown
### Cameras

- living-room → Main area, 180° wide angle
- front-door → Entrance, motion-triggered

### SSH

- home-server → 192.168.1.100, user: admin

### TTS

- Preferred voice: "Nova" (warm, slightly British)
- Default speaker: Kitchen HomePod
```

## Why Separate?

Skills are shared. Your setup is yours. Keeping them apart means you can update skills without losing your notes, and share skills without leaking your infrastructure.

---

## OpenClaw Cron Gotchas

- **`trigger.script` is CODE-evaluated, NOT a shell command.** Do NOT put shell one-liners (with `&&`, `.`, pipes) in it — they throw `SyntaxError: unexpected token in expression`. Fix: set `trigger: null` and put the run instruction in `payload.message` (an agentTurn payload tells the agent to run the script; cwd is the workspace root). Verified failure: hourly-github-backup cron errored 6× until fixed (see `.learnings/ERRORS.md` ERR-20260718-003).
- Cron `schedule` (`kind: cron`, `expr`, `tz`) runs purely on schedule; no `trigger` needed for time-based jobs (the weather-cache cron uses `trigger: null` successfully).

---

Add whatever helps you do your job. This is your cheat sheet.

## Tool Gotchas

### Reading secrets from `pass` in shell
- **Do NOT nest `$(pass show <name>)` inside a line that also has a heredoc (`<<'PY'`) or `export TOKEN=$(...)`** — bash throws `syntax error near unexpected token ')'`. The fix: write the token to a temp file, then read it:
  ```bash
  pass show github-pat-kendawson-online > /tmp/ghtoken.txt 2>/dev/null
  TOKEN=$(cat /tmp/ghtoken.txt | tr -d '\n')
  # ... use $TOKEN ...
  rm -f /tmp/ghtoken.txt
  ```
- Simple `export X="$(pass show ...)"` on its own line is fine (no heredoc). The collision only happens when combined with heredocs / multi-construct lines.

### Do NOT pipe command stdout into a `python3` heredoc
- `node ... | python3 - <<'PY' ...` or `curl ... | python3 - <<'PY' ...` frequently arrives **empty/garbled** to python → `JSONDecodeError: Expecting value: line 1 column 1`. Instead, write the producer's output to a temp file and parse the file in a separate step:
  ```bash
  node scripts/nextcloud.js files list --path "/Dev" > /tmp/nc/list.json
  python3 -c 'import json; d=json.load(open("/tmp/nc/list.json")); print([i["name"] for i in d["data"]])'
  ```
  The temp-file shim is the universal safe pattern for `node | python`, `curl | python`, etc. (Same root cause family as the `pass`+heredoc collision — avoid combining a producer and a heredoc consumer on one pipeline.)

### Fetching a FILE from Nextcloud (openclaw-nextcloud skill)
- Use `files get` — it's WebDAV under the hood, simplest path. Run from `skills/openclaw-nextcloud/` with `NEXTCLOUD_URL/USER/TOKEN` exported from `pass`.
- Response shape: `{"data": {"content": <str-of-bytes>, ...}}` — the bytes are a STRING inside `data.content` (not raw bytes, not base64). Extract byte-safely:
  ```bash
  node scripts/nextcloud.js files get --path "/Dev/<file>" > /tmp/nc/raw.json
  python3 - <<'PY'
  import json
  obj=json.loads(open('/tmp/nc/raw.json','rb').read().decode('utf-8'))
  open('/tmp/nc/out.jpg','wb').write(obj["data"]["content"].encode('utf-8'))
  PY
  ```
- **No vision/image model is configured** — the agent cannot auto-describe a downloaded image. If the file is an image, ask Ken for the text/HTML or a description.

### Reading Nextcloud **Deck** data (openclaw-nextcloud skill)
- **Read cards with `cards list --board <id>`, NOT `boards get`.** `boards get --board N` returns the board + stack list but does **NOT** expand the `cards` array (every stack shows 0 cards — a false empty). `cards list --board N` returns all cards with descriptions. Using `boards get` made the agent wrongly report an empty board and miss an existing card.
- Enumerate boards with `boards list`; read a single board's structure with `boards get`; read its **cards** with `cards list --board <id>`.
- Before concluding a board is empty or creating/duplicate cards, always re-check with `cards list`.
- Projects board = id 3; To Do List per-project board = id 9. Full board list: `boards list`.
- **Projects board stack order (project lifecycle):** Long Term → Short Term → One Off → Archived → Ongoing → Idea Hopper → **Prototypes** (added 2026-07-19). Prototypes is an **OPTIONAL** step — used only when Ken is exploring UI/UX or building a proof of concept. NOT every idea gets a prototype, and some prototypes may never become active projects. It sits *after* Idea Hopper but *before* a full-blown active project. Ken placed `pushupman` + `timeliner` there (working but rough, minimal-function prototypes). Moving a card between Projects stacks does NOT affect the per-project boards.
- Workflow notes: Projects board is the **source of truth for tracking projects** (stacks: Long Term / Short Term / One Off / Ongoing / Idea Hopper / Archived). It does NOT map 1:1 to GitHub repos. Populate one card at a time on Ken's signal — never bulk-scaffold from the repo list. See `.learnings/ERRORS.md` ERR-20260719-006/007 and LRN-20260719-003/004.

### Editing / creating Deck cards — gotchas (learned 2026-07-19)
- **`cards edit` REQUIRES `--stack <id>`** even when only changing `--description` (not optional). Get the card's stackId from `cards list --board N` first.
- **Never inline a multi-line / special-char description into the exec command** (apostrophes, newlines break shell quoting — same class as the `pass` inline issue). Write the text to a temp file and call the API from a Python heredoc.
- **Direct API `PUT .../cards/<id>` needs the FULL card object** (`title`, `description`, `type`, `owner`, `order`, `duedate`), not a partial `{description}` patch — a bare patch returns HTTP 400. The skill's `editCard` does GET-current → swap-field → PUT-full-object (scripts/nextcloud.js ~line 18941). Safest path: write desc to `/tmp/nc/*.txt`, then Python GET card → swap description → PUT full object. See `.learnings/ERRORS.md` ERR-20260719-008/009/010.
- **Card COLOR: the skill CLI (`cards edit`/`create`) has NO `--color` flag**, but the Deck API accepts `color` on a card object via PUT (add `"color": "<hex6>"` to the full payload). Deck stores color as 6-char hex WITHOUT `#` (e.g. BogenJS blue = `6ACDFF`). Card colors are COSMETIC ONLY — Ken uses them as a visual "what am I working on" marker (blue=current, green=done/recent, gray=archived); they carry NO status/code/date meaning. Never read logic into color. See `.learnings/LEARNINGS.md` LRN-20260719-005/008.
- **Bootstrapping a stalled/half-done refactor branch into Deck:** use `gh compare main...<branch>` + read key files to derive Done (user-confirmed completed work) / To Do (stubbed shells, unwired index, partially-converted endpoints, incomplete methods) / Backlog cards. This is AUTHORIZED bulk capture (user directed it) — distinct from the one-at-a-time rule which guards against auto-scaffolding WITHOUT direction. Keep Last-updated frozen (no code added). See `.learnings/LEARNINGS.md` LRN-20260719-006.

## Browser (managed Chromium)
- **Open a local page for QA:** call `browser` **`start`** (boots managed Chromium at `/usr/bin/chromium`, returns `cdpReady:true`, pid, `cdpPort`) FIRST, then `open` the URL with `profile="openclaw"`, then `act`/`snapshot` to verify.
- **Do NOT** use `browser action=open` with `profile="user"` or `profile="openclaw"` as the first step — it fails when no Chrome is running with remote debugging (`Could not connect to Chrome` / `Could not find DevToolsActivePort`). The `open` action only works AFTER `start`.
- **Dev server:** launch with exec `background: true` (a managed session pid). Inline `nohup ... &` inside a normal exec call gets SIGTERM'd before it binds. See `.learnings/ERRORS.md` ERR-20260719-014.
- **Verify hover/focus CSS states** by reading the matched stylesheet rule (`document.styleSheets[...].cssRules`, `selectorText === '.x'`), NOT `getComputedStyle().opacity` — the automation cursor often leaves the element hovered, so computed reports the revealed state even at rest. See `.learnings/LEARNINGS.md` LRN-20260719-015.

## Email (Himalaya)

- Agent inbox: `nextcloud@kendawson.cloud`. **Hosted on Hostinger** (`imap.hostinger.com` / `smtp.hostinger.com`) — standard IMAP, not Nextcloud mail. The account name is "nextcloud" only because it's shared with the Nextcloud server for notifications. Himalaya now uses its default config at `~/.config/himalaya/config.toml` (working `nextcloud` account) — **no `--config` flag needed**; just run `himalaya ...`.
- **Never** use `--account Kens-Agents` or restore `~/.config/himalaya/config.toml.dead` — that old default account hangs on IMAP connect. The real account name is `nextcloud`.
- **Send cap (hard rule):** Himalaya may report an error even when SMTP send SUCCEEDED (the post-send "save to Sent" IMAP step can fail). A failed-looking send is NOT safe to blindly retry. **MAX 3 send attempts per email, then STOP and report to the user.** Prevents duplicate-blast loops.
- Auth via Linux `pass` (`pass show email-pass`) — no password needed/remembered. GPG agent may time out; if `pass show` fails with a GPG prompt, flag it rather than retrying blindly.
- Confirm before sending, deleting, or moving many messages.

### Hostinger IMAP namespace (fixed 2026-07-24)
- **This is Hostinger mail** (`imap.hostinger.com` / `smtp.hostinger.com`), not Nextcloud — the account name is `nextcloud@kendawson.cloud` only because it's shared with the Nextcloud server. Standard IMAP, not Nextcloud mail.
- **Trash folder alias** was wrong: `folder.aliases.trash = "Trash"` → fixed to `"INBOX.Trash"`. Without this, `himalaya message delete` fails with `Client tried to access nonexistent namespace` because Hostinger uses the `INBOX.` prefix for all subfolders.
- **Deleting permanently:** `message delete` moves to Trash; to permanently purge, move messages to `INBOX.Trash` first (via `message move INBOX.Trash <ids>`), then run `message delete <ids> --folder INBOX.Trash`. If messages linger after delete, run `himalaya folder expunge INBOX.Trash`.

## Hostinger Mail API (Agentic Mail)

- **CLI wrapper**: `scripts/email-api/hostinger_mail.py` — same pattern as `scripts/nextcloud.js`. All commands output JSON.
- **Mailbox**: `agents@kendawson.cloud` (resource ID: `AC4ff97111c6451fcbe67f2be5d228`). This is a **separate** mailbox from the himalaya account (`nextcloud@kendawson.cloud`).
- **Auth**: `pass show hostinger-api-token-email` (NOT `hostinger-api-token` — that's for the domains MCP server).
- **Run with venv**: `.venv/bin/python3 hostinger_mail.py <command>` from `scripts/email-api/`. The SDK is in `.venv/` (LMDE blocks system-wide pip).
- **Hostinger namespace**: all subfolders use `INBOX.` prefix (INBOX, INBOX.Sent, INBOX.Trash, INBOX.Junk, INBOX.Drafts).
- **Safety**: send cap = 3 attempts max per email. Delete is PERMANENT (no Trash) — always move to `INBOX.Trash` first for safe deletion. Confirm before sending, deleting, or moving many messages.
- **Diagnostic**: `test_api.py` in same directory — prints raw API responses for troubleshooting.

## Related

- [Agent workspace](/concepts/agent-workspace)

## Git / GitHub

### Pushing to `kens-agents` repos (email privacy restriction)
- GitHub rejects pushes to `kens-agents` with: `push declined due to email privacy restrictions`. Cause: the commit **author OR committer** email isn't a verified email on the `kens-agents` account (e.g. local git uses `kendawson@proton.me`, but `kens-agents` has **no public email**). GitHub checks BOTH author and committer.
- **Fix:** re-author the commit with the `kens-agents` GitHub **noreply** address: `94186770+kens-agents@users.noreply.github.com` (format: `<user_id>+<login>@users.noreply.github.com`; get id via `gh api /user --jq '.id'`).
  ```bash
  NOREPLY="94186770+kens-agents@users.noreply.github.com"
  GIT_AUTHOR_NAME="Ken's Agents" GIT_AUTHOR_EMAIL="$NOREPLY" \
  GIT_COMMITTER_NAME="Ken's Agents" GIT_COMMITTER_EMAIL="$NOREPLY" \
  git commit --amend --no-edit
  git push origin master
  ```
- **Gotcha:** `git commit --amend --reset-author --author=...` FAILS (`options cannot be used together`). Use the `GIT_AUTHOR_*` / `GIT_COMMITTER_*` env-vars instead — that sets both author AND committer. The committer is the one that usually trips the restriction.
- **Better:** set this as the default git identity for the workspace so future commits don't need amending: `git config user.email "$NOREPLY"` (optional — only if you want it persistent).

### RESOLVED (2026-07-18): workspace git identity is now permanent
- The workspace `~/.openclaw/workspace` git identity is set to the noreply address permanently:
  - `user.name = "Ken's Agents"`, `user.email = "94186770+kens-agents@users.noreply.github.com"`
- So **future pushes just work** — no per-commit amending needed. The amend/env-var dance above is only for OTHER repos (e.g. `~/Agents/<project>` clones) that still have a stale/personal git email.
- **Account context:** `kens-agents` primary email is `agents@kendawson.online` (verified), proton is backup. "Keep my email private" is LEFT ON intentionally — GitHub uses the noreply for web ops, and we use noreply in CLI git too, so the real email never lands in commit history. Do NOT uncheck email privacy (would leak `agents@kendawson.online` into commits).

## Pass Credential Entries
All credentials in Linux `pass`. Refreshed 2026-07-16.

| Entry | Purpose |
|-------|---------|
| `brave-search-api-key` | Brave search API |
| `email-pass` | Email password (GPG decryption) |
| `email-user` | Email account username (agents@kendawson.cloud) |
| `github-pass` | GitHub personal account PAT |
| `github-url` | GitHub base URL |
| `github-user` | GitHub username |
| `nextcloud-token` | Nextcloud app password |
| `nextcloud-url` | Nextcloud URL |
| `nextcloud-user` | Nextcloud username |
| `telegram-bot` | Telegram bot token |
| `telegram-id` | Telegram user ID |
| `openclaw-auth-token` | OpenClaw auth token |
| `hostinger-api-token` | Hostinger API (full-access, domains/portfolio MCP) |
| `hostinger-api-token-email` | Hostinger Agentic Mail API (scoped to agents@kendawson.cloud) |
| `test/secret` | Testing/verification |

**GPG unlock:** GPG agent may time out. Ken must re-unlock via `~/bin/startup-gpg.sh`. If `pass show` fails with a GPG prompt, flag it rather than retrying blindly.

## Hostinger Domains MCP — BUILT + WIRED + LIVE

- **Read-only MCP server**, registered as `hostinger` via `openclaw mcp add ... --transport stdio`. Three tools: `list_domains`, `list_websites`, `get_domain_details`.
- **Code path:** `scripts/hostinger/hostinger-domains-mcp-server.js`
- **API base:** `https://developers.hostinger.com`
  - `/api/domains/v1/portfolio` — domain portfolio (filters: status/search/limit/cursor)
  - `/api/domains/v1/portfolio/{domain}` — per-domain detail
  - `/api/hosting/v1/websites` — classic hosting websites
- **Token:** `pass` entry `hostinger-api-token` (FULL-ACCESS). Read at startup via `pass show` — NOT hardcoded, NOT in openclaw.json.
- **⚠️ Cloudflare:** API behind Cloudflare; 403s default script user-agents (Error 1010). Handler sends a browser-like `User-Agent` header.
- **Live domains:** kendawson.cloud, freetv.today, solacenetwork.org, kendawson.online, em3k.org, jesusprayer.net (expire 2027–2028).
- **node_modules/** excluded from USB backup.
- **Forward plan:** migrate to official Hostinger MCP server (`npm install -g hostinger-api-mcp`) when next doing Hostinger MCP work. Our custom read-only server is deprecated in favor of the official one.
