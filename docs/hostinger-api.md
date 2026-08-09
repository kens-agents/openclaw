# Hostinger API Reference

This document covers workspace-specific Hostinger API details that support the behavioral rules in `MEMORY.md` and environment how-tos in `TOOLS.md`.

## Three-Layer API Architecture

| Layer | Purpose | Access Method | Tools/Scope |
|-------|---------|---------------|-------------|
| **General** | Domains, DNS, hosting, VPS, billing | Official MCP server (`hostinger-api` tools) | domains, DNS, hosting, VPS, billing |
| **Mail Provisioning** | Mailbox CRUD, tokens, forwarders | MCP tools with `mail_*` prefix | mail provisioning (e.g., `mail_listMailboxesV1`) |
| **Agentic Mail** | Read/send/search/move/delete messages | CLI wrapper (inside `skills/hostinger/scripts/mail/`) | Agentic Mail API (scoped to `agents@kendawson.cloud`) |

### Critical Distinctions
- **`hostinger-api-token`** = full-access token (MCP layer) → set via `pass show hostinger-api-token` in `openclaw.json`.
- **`hostinger-api-token-email`** = mailbox-scoped token (Agentic Mail layer) → use in `scripts/mail/hostinger_mail.py` (inside the hostinger skill).
- **Never confuse these tokens** — using the wrong one causes authentication errors.

## Tool Name Mapping

| API Category | Tool Name Pattern | Example |
|--------------|-------------------|---------|
| Domains | `hostinger-api__domains_<method>V1` | `hostinger-api__domains_getDomainListV1` |
| Mail | `hostinger-api__mail_<method>V1` | `hostinger-api__mail_listMailboxesV1` |

*Note: Names auto-truncate to provider-safe length (256 chars max).*

## Diagnostic Steps

When API behavior is unclear:
1. Verify token scope: `pass show hostinger-api-token` (for MCP) vs `pass show hostinger-api-token-email` (for CLI wrapper)
2. Run diagnostic: `python3 skills/hostinger/scripts/mail/hostinger_mail.py --help`
3. Check MCP tool availability: `openclaw mcp tools hostinger-api`

## Live Domains

| Domain | Expiration |
|--------|------------|
| kendawson.cloud | 2027 |
| freetv.today | 2028 |
| solacenetwork.org | 2027 |
| kendawson.online | 2028 |
| em3k.org | 2027 |
| jesusprayer.net | 2027 |

> ℹ️ See `TOOLS.md` for implementation guidelines and `MEMORY.md` for behavioral rules (e.g., email signature requirements). All Hostinger scripts now live in `skills/hostinger/`.
