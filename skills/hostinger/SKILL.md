---
name: "hostinger"
description: "Unified interface for Hostinger account management, including domains, mailboxes, WHOIS, DNS, and file operations (SSH/SCP) with strict safety gates."
---

# Hostinger Skill

## Overview
A unified skill to manage all aspects of your Hostinger account via the Hostinger MCP server and supporting scripts. Features include domain registration, WHOIS management, mailbox monitoring, DNS configuration, and controlled file access (SSH/SCP) with strict safety gates.

## Categories
- **Domains**: Check availability, register, list, renew, manage forwarding, privacy, locks
- **Mail**: List orders, mailboxes, check quotas, send/receive (via CLI)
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

## Security Notes
- **Two distinct tokens must never be confused** — see Credentials & Secrets Inventory above
- **Token mismatch causes:** wrong token → scope errors (too little) or security risk (too much)
- **GPG keyring unlock required** for email and SSH operations; SSH passphrase unlocks pass which unlocks credential chain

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
| `hostinger-api-token` | Full-access API token (domains, DNS, hosting, billing, mail provisioning) | MCP server env var bootstrap |
| `hostinger-api-token-email` | Mailbox-scoped token for `agents@kendawson.cloud` | Agentic Mail CLI (`email-api/hostinger_mail.py`) |
| `hostinger-ssh-pass` | SSH password for Hostinger server `212.85.28.142:65002` | `ssh_hostinger.py`, `scp_hostinger.py` |

GPG identity: `Ken's Agents` (rsa3072/5C0CF94F171CA81D) — signing key used by pass for decryption.

### Mail API Token Per-Domain Requirement
The Hostinger Mail API requires a **per-domain API token** created in hPanel before an agent can access any mailbox inbox. The `hostinger-api-token-email` is currently scoped to `kendawson.cloud`. Other domains (`kendawson.online`, `jesusprayer.net`, etc.) will fail until their own Mail API tokens are set up in hPanel.

## Implementation Notes
- Uses `hostinger-api` MCP server (268+ tools)
- Integrates `scripts/hostinger/email-api/hostinger_mail.py` for mailbox operations
- Includes `ssh_hostinger.py` and `scp_hostinger.py` for file access (controlled)
- All operations require valid Hostinger tokens (`hostinger-api-token` and `hostinger-api-token-email`)
- **Machine-readable API spec:** `docs/hostinger-openapi-1.8.0.json` (Hostinger General API, 173 endpoints) — use for programmatic endpoint discovery
- **Mail API spec:** `scripts/hostinger/email-api/hostinger-mail-api.json` (18 endpoints)
