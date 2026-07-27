# scripts/hostinger/ — Hostinger Tools

Official MCP server, Agentic Mail CLI wrapper, and API reference documentation.

## Architecture

| Layer | Tool | Purpose | Transport |
|-------|------|---------|-----------|
| **General API** | `hostinger-api-mcp` (npm-global) | Domains, DNS, hosting, VPS, billing, mail provisioning, WordPress, ecommerce — 268 MCP tools | stdio (MCP) |
| **Agentic Mail** | `email-api/hostinger_mail.py` (Python CLI) | Day-to-day email for `agents@kendawson.cloud` | exec (shell) |

See `email-api/README.md` for full Agentic Mail documentation (usage, safety rules, signature policy, credentials).

## Official MCP Server

- **Install:** `npm install -g hostinger-api-mcp --prefix ~/.npm-global`
- **Binary:** `~/.npm-global/bin/hostinger-api-mcp`
- **Registration:** `hostinger-api` via `openclaw mcp add ... --transport stdio`
- **Auth:** `HOSTINGER_API_TOKEN` env var from `pass show hostinger-api-token` (full-access token)
- **Tool names:** `hostinger-api__<category>_<method>V1` (auto-truncated)
- **Live domains:** kendawson.cloud, freetv.today, solacenetwork.org, kendawson.online, em3k.org, jesusprayer.net

### Token Separation (CRITICAL)

| `pass` entry | Scope | Used by |
|--------------|-------|---------|
| `hostinger-api-token` | Full-access (domains, DNS, hosting, billing, mail provisioning) | MCP server env var |
| `hostinger-api-token-email` | Scoped to `agents@kendawson.cloud` mailbox only | Agentic Mail CLI |

**Never confuse these** — wrong token grants too much access or fails with scope errors.

## API Reference

| File | Source | Description |
|------|--------|-------------|
| `hostinger-openapi-1.8.0.json` | Hostinger | General API (173 endpoints) — domains, DNS, hosting, VPS, billing |
| `email-api/hostinger-mail-api.json` | Hostinger Mail | Agentic Mail API (18 endpoints) — message ops, folders, send, search |

Latest specs: https://developers.hostinger.com (general) and https://api.mail.hostinger.com (mail)

## Disaster Recovery

1. Restore workspace + `openclaw.json` from USB backup
2. Reinstall npm-global packages: `npm install -g hostinger-api-mcp openclaw --prefix ~/.npm-global`
3. Recreate email-api venv: `cd email-api && python3 -m venv .venv && .venv/bin/pip install -r requirements.txt`
4. Reload MCP servers: `openclaw mcp reload`
5. Unlock GPG: `~/bin/startup-gpg.sh`
6. Verify: test a domain list call via MCP

See `scripts/backup/packages.txt` for full package version reference.
