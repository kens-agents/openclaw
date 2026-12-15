# Hostinger API Reference

This document covers workspace-specific Hostinger API details that support the behavioral rules in `MEMORY.md` and environment how-tos in the `## Tools` section of `AGENTS.md`.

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

## Hostinger MCP Server Limitations

The `hostinger-api-mcp` server (v1.22.0) does **not** expose Agentic Mail inbox access (read/send/search/delete messages). It only supports:

- Mailbox provisioning and token management
- Webhook creation, listing, updating, and deletion
- Auto-reply management
- Delivery log retrieval

For Agentic Mail operations (reading inbox, sending, searching), the `hostinger_mail.py` CLI script remains the only interface.

## Mail API Webhook Integration (Real-Time Email)

Hostinger can POST new-email notifications to an HTTPS endpoint via the Mail API
`message.received` webhook event. This is an **optional real-time channel** —
cron-based polling (`check-email-inbox`, every 2h) remains the primary method.

### Architecture

```
[Hostinger Mail API] -> POST https://webhooks.kendawson.link/hooks/email-receiver
  (Authorization: Bearer <same value as hooks.token>)
[Cloudflare Edge] (HTTPS, DDoS protection, SSL)
[Cloudflare Tunnel] (outbound-only cloudflared, no port forwarding)
[OpenClaw Gateway] :18789/hooks/email-receiver
  (Validates Bearer token -> agent action)
[Agent Action] -> check_email.py --read -> fetch bodies + authorize senders
```

### Gateway Configuration (`openclaw.json`)

```json
{
  "hooks": {
    "enabled": true,
    "path": "/hooks",
    "token": "<bearer-token>",
    "mappings": [
      {
        "match": { "path": "/email-receiver" },
        "action": "agent",
        "name": "Hostinger email webhook",
        "messageTemplate": "Hostinger email webhook received. Run /home/ken/.openclaw/workspace/skills/hostinger/scripts/mail/check_email.py with the --read flag.",
        "deliver": false
      }
    ]
  }
}
```

### Security Workflow

1. Gateway validates the Bearer token before injecting the message.
2. The webhook message is tagged `EXTERNAL/UNTRUSTED` per OpenClaw's security wrapper.
3. `check_email.py` performs its own checks: GPG keyring unlock pre-check (`pass show test/secret`) and authorized-sender verification (only `kendawson.online`, `kendawson.cloud`, `hahanospam@gmail.com`).
4. External senders are escalated to Ken for manual review - their instructions are never auto-executed.

### Key Design Decisions

- **No standalone server** - uses OpenClaw's built-in hooks system; only `cloudflared` is the additional process.
- **Webhook status must be checked separately** — Hostinger's `status: active` field means the webhook is configured to attempt delivery, not that delivery is succeeding. A paused webhook will not deliver events even if the endpoint is reachable and auth is correct.
- **A Gateway restart alone does NOT unpause a Hostinger webhook** — the webhook status must be updated via the Hostinger Mail API (e.g., `mail_updateWebhookV1` with `status: "active"`).
- **Cron remains primary** - webhook is an advanced-user addon; cron job still runs every 2 hours as fallback.
- **Webhook-scoped to direct deliveries** - the `message.received` event fires only for emails delivered directly to `agents@kendawson.cloud`, not forwarded aliases.
- **Dedicated sessions** - webhooks spawn isolated agent sessions (not `agent:main:main`) to preserve main session history.

## Live Domains

| Domain | Expiration |
|--------|------------|
| kendawson.cloud | 2027 |
| freetv.today | 2028 |
| solacenetwork.org | 2027 |
| kendawson.online | 2028 |
| em3k.org | 2027 |
| jesusprayer.net | 2027 |

> ℹ️ See the `## Tools` section of `AGENTS.md` for implementation guidelines and `MEMORY.md` for behavioral rules (e.g., email signature requirements). All Hostinger scripts now live in `skills/hostinger/`.
