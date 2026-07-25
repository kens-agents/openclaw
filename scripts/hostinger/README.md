# scripts/hostinger/ — Hostinger Tools

All Hostinger-related tooling in one place: official MCP server, Agentic Mail
CLI wrapper, and API reference documentation.

## Architecture

| Layer | Tool | Purpose | Transport |
|-------|------|---------|-----------|
| **General API** | `hostinger-api-mcp` (npm-global) | Domains, DNS, hosting, VPS, billing, mail provisioning, WordPress, ecommerce — 268 MCP tools | stdio (MCP) |
| **Agentic Mail** | `email-api/hostinger_mail.py` (Python CLI) | Day-to-day email: read, send, search, move, delete, flags — for `agents@kendawson.cloud` | exec (shell) |
| **Mail provisioning** | `hostinger-api-mcp` (mail_* tools) | Mailbox CRUD, API tokens, forwarders, autoreplies, webhooks — admin side | stdio (MCP) |

### Why two separate tools for mail?

The MCP server handles **mailbox administration** (create/delete mailboxes,
manage forwarders, autoreplies, API tokens). The CLI wrapper handles **message
operations** (read, send, search, move, flag, delete) with safety rules that
MCP tools can't enforce:

- **Signature mandatory** — every outgoing message to humans appends
  `signature.txt` (gives recipients a contact path: `help@kendawson.online`)
- **3-retry send cap** — retries with backoff (2s, 4s), then stops and reports
- **15-min duplicate cooldown** — same recipients + subject blocked within 15 min

## Official MCP Server — hostinger-api-mcp

- **Install:** `npm install -g hostinger-api-mcp --prefix ~/.npm-global`
- **Binary:** `hostinger-api-mcp` at `~/.npm-global/bin/`
- **Registration:** `hostinger-api` via `openclaw mcp add ... --transport stdio`
- **Auth:** `HOSTINGER_API_TOKEN` env var (from `pass show hostinger-api-token`)
  — full-access token. OAuth bypassed when token is present.
- **Tool name format:** `hostinger-api__<category>_<method>V1`
  (e.g. `hostinger-api__domains_getDomainDetailsV1`)
  — names auto-truncated to fit provider-safe length
- **Scope:** include filter set to domains, DNS, hosting (website info),
  mail provisioning, billing catalog. 268 is too many for the context window —
  add more categories as needed via `openclaw mcp tools hostinger-api --include "..."`
- **Scoped binaries:** `hostinger-domains-mcp`, `hostinger-dns-mcp`,
  `hostinger-hosting-mcp`, `hostinger-mail-mcp`, `hostinger-vps-mcp`,
  `hostinger-billing-mcp`, etc. (each covers one API area)
- **Live domains:** kendawson.cloud, freetv.today, solacenetwork.org,
  kendawson.online, em3k.org, jesusprayer.net (expire 2027–2028)

### Previous custom MCP server (deprecated)

- Old code archived at `scripts/old-mcp-code/` — Node.js MCP server with
  3 read-only tools (`list_domains`, `list_websites`, `get_domain_details`).
- Replaced by official `hostinger-api-mcp` on 2026-07-24.
- Do NOT re-register. Kept for reference only.
- **⚠️ Cloudflare gotcha** from old server: API behind Cloudflare; 403s default
  script user-agents (Error 1010). The official MCP handles this internally.

## Agentic Mail CLI — email-api/

See `email-api/README.md` for full documentation.

Quick reference:

- **CLI:** `.venv/bin/python3 hostinger_mail.py <command>` (from `email-api/`)
- **Mailbox:** `agents@kendawson.cloud` (resource ID: `AC4ff97111c6451fcbe67f2be5d228`)
- **Auth:** `pass show hostinger-api-token-email` (NOT `hostinger-api-token`)
- **Public alias:** `bert@kendawson.cloud` → forwards to `agents@kendawson.cloud`
- **Subcommands:** `account`, `folders list`, `messages list/read/get/send/delete/move/search/flags`, `webhooks list`
- **Hostinger namespace:** `INBOX.` prefix for all subfolders
- **Safety:** 3-retry send cap, 15-min duplicate cooldown, mandatory signature

## API Reference Documentation

| File | Source | Size | Description |
|------|--------|------|-------------|
| `hostinger-openapi-1.8.0.json` | Hostinger | 570KB | General API: domains, DNS, hosting, VPS, billing, ecommerce, agency-hosting (173 endpoints) |
| `email-api/hostinger-mail-api.json` | Hostinger Mail | 104KB | Agentic Mail API: mailbox message ops, folders, send, search, webhooks (18 endpoints) |

**Live docs (latest specs always available here):**
- General API: https://developers.hostinger.com
- Agentic Mail API: https://api.mail.hostinger.com

### Three-layer API structure

| API | Scope | MCP Server | SDK |
|-----|-------|-----------|-----|
| **Hostinger General** | Domains, DNS, hosting, VPS, billing | `hostinger-api-mcp` (npm, stdio, 268 tools) | `hostinger/api-python-sdk` |
| **Mail Provisioning** | Mailbox CRUD, tokens, forwarders, autoreplies, webhooks | Included in `hostinger-api-mcp` (31 tools) | Included in general SDK |
| **Agentic Mail** | Message read/send/search/move/delete/flags | `mcp.mail.hostinger.com/mcp` (remote HTTP) | `hostinger-mail-api` (pip) |

## Disaster Recovery

1. Restore workspace + `openclaw.json` from USB backup
2. Reinstall npm-global packages:
   ```bash
   npm install -g hostinger-api-mcp --prefix ~/.npm-global
   npm install -g openclaw --prefix ~/.npm-global
   ```
3. Recreate email-api Python venv:
   ```bash
   cd scripts/hostinger/email-api
   python3 -m venv .venv
   .venv/bin/python3 -m pip install -r requirements.txt
   ```
4. Reload MCP servers: `openclaw mcp reload`
5. Unlock GPG: `~/bin/startup-gpg.sh` (unlocks `pass` for tokens)
6. Verify: `hostinger-api__domains_getDomainListV1` should return domain list

See `scripts/backup/packages.txt` for full package version reference.

## Token Separation (CRITICAL)

| `pass` entry | Scope | Used by | Do NOT confuse |
|--------------|-------|---------|----------------|
| `hostinger-api-token` | Full-access (domains, DNS, hosting, billing, mail provisioning) | `hostinger-api-mcp` env var | with `hostinger-api-token-email` |
| `hostinger-api-token-email` | Scoped to `agents@kendawson.cloud` mailbox only | `email-api/hostinger_mail.py` | with `hostinger-api-token` |

These are **different tokens** with different scopes. Using the wrong one will
either grant too much access or fail with scope errors.
