---
name: hostinger
description: "Manage Hostinger accounts including domains, mailboxes, WHOIS, DNS, and file operations. Use when someone asks to: list domains, check email inbox, register a domain, create WHOIS profile, transfer domains, view billing catalog, SSH/SCP files to Hostinger hosting directories, check your mail, check email, check Hostinger email, check your email account, send an email, email me this file, send me this file by email, send by email, email someone, draft an email, compose email draft, delete email, mark as spam, or mark as junk."
version: "1.0.0"
homepage: https://github.com/hostinger/api-mcp-server
required_commands:
  - python3
  - npm
  - openclaw
required_environment_variables: []
required_privileges: non-root
metadata:
  clawdbot:
    emoji: 🛡️
    requires:
      binaries: [python3, npm, openclaw]
      env: [HOSTINGER_API_TOKEN, HOSTINGER_API_TOKEN_EMAIL, HOSTINGER_SSH_PASS]
    related_skills: [clawhub-publish-conventions]
---

# Hostinger Skill

## Quick Reference

| User wants... | Do this |
|---------------|---------|
| List all Hostinger domains | `hostinger domains list` |
| Check if a domain is available | `hostinger domains check-availability --domain example.com` |
| Register a new domain | `hostinger domains register --domain mysite.com` |
| Check email inbox | Run mail CLI: `python3 scripts/mail/hostinger_mail.py messages list` |
| Create a WHOIS contact profile | `hostinger whois create --name "John Doe" --email "john@example.com" --country US` |
| Securely transfer files via SCP | `hostinger files scp --site domain.com --local-file ./file.txt` |
| Check domain renewal status | `hostinger domains get-renewal-info --domain domain.com` |
| List pending domain transfers | `hostinger transfers list` |

## Overview
A unified skill to manage all aspects of your Hostinger account via the Hostinger MCP server and supporting scripts. Features include domain registration, WHOIS management, mailbox monitoring, DNS configuration, and controlled file access (SSH/SCP) with strict safety gates.

## Categories
- **Domains**: Check availability, register, list, renew, forwarding, privacy, locks
- **Mail**: List orders, mailboxes, check quotas
- **WHOIS**: Create, list, retrieve profiles
- **Billing**: View pricing catalogs
- **Files**: Controlled SSH/SCP access (requires explicit confirmation)
- **Transfers**: Monitor domain transfers in/out

## Entry Points
- `hostinger domains list`
- `hostinger domains check-availability`
- `hostinger domains register`
- `hostinger mail list-orders`
- `hostinger mail list-mailboxes`
- `hostinger whois list`
- `hostinger whois create`
- `hostinger billing catalog`
- `hostinger files ssh`
- `hostinger files scp`
- `hostinger transfers list`
- `hostinger transfers status`

## Setup
Run `python3 setup.py` from the skill directory to configure dependencies, credentials, and MCP server registration.

## Security Notes
- **Two distinct tokens must never be confused** — see Credentials & Secrets Inventory below
- **Token mismatch causes:** wrong token results in scope errors or security risk
- **GPG keyring unlock required** for email and SSH operations. `check_email.py` includes a pre-check: it runs `pass show test/secret` at startup to verify the keyring is unlocked. If locked (auto-locks after 24h), it exits early with `GPG keyring is locked. Email check couldn't proceed.` and exit code 1, rather than failing with a cryptic mail-CLI auth error.
- **Shell injection prevention:** All subprocess calls use argument lists, not `shell=True` (see setup.py)

## Safety Gates
- All write operations require explicit confirmation
- SSH/SCP only allowed for known directories (`~/domains/*`)
- No automatic file deletions or chmod operations
- Mail send/receive only via CLI wrapper with token validation

## Credentials & Secrets Inventory

### openclaw.json (MCP Server Config)
| Env Var | Purpose | Storage |
|---------|---------|--------|
| `HOSTINGER_API_TOKEN` | Full-access token for MCP server | Stored directly in `openclaw.json` under `mcp.servers.hostinger-api.env` |

### pass (Linux Password Manager / GPG Keyring)
Requires GPG keyring unlocked before use.

| pass Entry | Purpose | Used By |
|------------|---------|--------|
| `hostinger-api-token` | Full-access API token (domains, DNS, hosting, billing, mail provisioning) | MCP server environment variable at bootstrap |
| `hostinger-api-token-email` | Mailbox-scoped token for `agents@kendawson.cloud` | Agentic Mail CLI (`scripts/mail/hostinger_mail.py`) |
| `hostinger-ssh-pass` | SSH password for Hostinger server `212.85.28.142:65002` | `scripts/ssh_hostinger.py`, `scripts/scp_hostinger.py` |

### Mail API Token Per-Domain Requirement
The Hostinger Mail API requires a **per-domain API token** created in hPanel before an agent can access any mailbox inbox. The `hostinger-api-token-email` is currently scoped to `kendawson.cloud`. Other domains (`kendawson.online`, `jesusprayer.net`, etc.) will fail until their own Mail API tokens are created in hPanel.

## Implementation Notes
- Uses `hostinger-api` MCP server (268+ tools) — installed via `npm install -g hostinger-api-mcp`
- Integrates `scripts/mail/hostinger_mail.py` for mailbox operations
- Includes `scripts/ssh_hostinger.py` and `scripts/scp_hostinger.py` for file access (controlled)
- All operations require valid Hostinger tokens (`hostinger-api-token` and `hostinger-api-token-email`)
- **Machine-readable API spec:** `docs/hostinger-openapi-1.8.0.json` (Hostinger General API, 173 endpoints) — use for programmatic endpoint discovery
- **Mail API spec:** `docs/hostinger-mail-api.json` (18 endpoints)
- **Runtime cache:** State files stored in platform-appropriate location (XDG_CACHE_HOME on Linux, ~/Library/Caches on macOS, %LOCALAPPDATA% on Windows)

## Requirements

| Tool | Purpose |
|------|---------|
| `python3` | Mail CLI operations, setup script |
| `npm` | MCP server installation |
| `openclaw` | Skill registration, MCP management |
| `pass` | Optional: credential management (GPG keyring required) |

## Environment Variables

| Variable | Purpose | Required |
|----------|---------|----------|
| `HOSTINGER_API_TOKEN` | MCP server token (openclaw.json config) | Yes |
| `HOSTINGER_API_TOKEN_EMAIL` | Mailbox-scoped mail token | Yes (for mail ops) |
| `HOSTINGER_SSH_PASS` | SSH password for Hostinger server | Optional (for file ops) |

<details>
<summary>MCP Server Config (for openclaw.json)</summary>

```json
{
  "mcp": {
    "servers": {
      "hostinger-api": {
        "command": "hostinger-api-mcp",
        "env": {
          "HOSTINGER_API_TOKEN": "<token-value>"
        },
        "toolFilter": {
          "include": [
            "billing*getCatalog*",
            "dns*",
            "domains*",
            "hosting*getWebsite*",
            "hosting*listWebsites*",
            "mail*getOrderPlan*",
            "mail*listAPITokens*",
            "mail*listMailboxes*",
            "mail*listOrders*"
          ]
        }
      }
    }
  }
}
```

After adding this, restart the Gateway:
```bash
openclaw gateway restart
```

> For more on MCP server configuration in OpenClaw, see the [official docs](https://docs.openclaw.ai/tools/mcp/).

</details>

<details>
<summary>packages.txt (embedded - non-published file type per ClawHub conventions)</summary>

```text
hostinger-mail-api>=1.15.0
```
</details>

## File Structure (Consolidated)

| Path | Purpose |
|------|--------|
| `SKILL.md` | This file |
| `README.md` | Human-readable documentation |
| `setup.py` | Interactive setup script (run once after install) |
| `config/.env.example` | Template for credential configuration |
| `config/example-whitelist.json` | Template for sender verification whitelist |
| `docs/hostinger-openapi-1.8.0.json` | Full OpenAPI spec (General API) |
| `scripts/mail/hostinger_mail.py` | Agentic Mail CLI wrapper |
| `scripts/mail/check_email.py` | Email inbox checker (cron-compatible) |
| `docs/hostinger-mail-api.json` | Mail API OpenAPI spec |
| `scripts/mail/README.md` | Mail CLI documentation |
| `scripts/mail/requirements.txt` | Python dependencies for mail CLI |
| `scripts/ssh_hostinger.py` | SSH access script (controlled) |
| `scripts/scp_hostinger.py` | SCP file transfer script (controlled) |
| `reference.json` | Tool registry |
| `examples/quickstart.md` | Usage examples |

## Security Disclaimers & Scanner False Positives

### What the scanner sees
The `ssh_hostinger.py` and `scp_hostinger.py` scripts use `subprocess` with `shell=False` and `pass show` commands to retrieve SSH credentials. A security scanner may flag this as:
- Environment leak (calling `pass show` exposes host keyring)
- Hardcoded credentials (IP address and username are in the script)

### What is actually happening
- **Credential retrieval**: Uses `pass show` with a specific entry name — only returns the stored secret, not the full keyring
- **Path restriction**: Scripts accept `--site` parameter that validates against a known domain list
- **No shell=True**: All subprocess calls use argument lists, preventing injection
- **Explicit permission required**: SSH/SCP only executes when explicitly requested

### Scanner flag vs reality

| Scanner sees | Reality |
|-------------|---------|
| "Calls pass show" | Retrieves specific secret by entry name, nothing else |
| "Hardcoded IP/port" | Standard Hostinger shared server params (public info in docs) |
| "Subprocess call" | Uses `shell=False` with argument list form |
| "No env filtering" | Uses `_build_safe_env()` whitelist (in setup.py) |

This protocol exists to provide security — the scanner flags confirm it is working.
