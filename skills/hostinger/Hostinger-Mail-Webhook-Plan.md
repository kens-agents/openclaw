# Hostinger Mail Webhook Implementation

## Status: ✅ Complete

The webhook system is fully operational. This document is retained for reference.

## Current State
- Email checking is done via cron job every 2 hours (configurable) — **primary mechanism**
- Webhook receiver at `https://webhooks.kendawson.link/hooks/email-receiver` — **real-time trigger**
- Both mechanisms work independently; webhook is an optional addon

## Completed Implementation

### Webhook Configuration
- **Hostinger Mail API**: Webhook created for `message.received` event
- **Bearer token**: `dc51f0742ce26967a0b310c33acd7ba25d8071e3daf970f6d02c246cdd2b8306`
- **Endpoint**: `https://webhooks.kendawson.link/hooks/email-receiver`
- **Token stored in**: `openclaw.json` → `hooks.token`

### Architecture
The webhook uses OpenClaw Gateway's native hooks config — no standalone server needed:

```
[Hostinger Mail API] → POST https://webhooks.kendawson.link/hooks/email-receiver
        (Authorization: Bearer dc51f0...8306)
        v
[Cloudflare DNS] webhooks.kendawson.link CNAME → Cloudflare tunnel
        v
[Cloudflare Edge] (HTTPS, DDoS protection, SSL)
        v
[Encrypted Tunnel] (outbound-only via cloudflared)
        v
[OpenClaw Gateway] :18789/hooks/email-receiver
        (Validates Bearer token)
        v
[Agent Action] → check_email.py --read
```

### What Was Removed
- `webhook_receiver.py` — standalone Python HTTP server on port 3001 (superseded)
- `webhook-secret.txt` — secret now in `openclaw.json`
- Apache vhost on port 3001 — shut down
- PHP workaround — no longer needed

### Key Decisions
- Cron polling remains the primary/fallback mechanism
- Webhook just signals "check now" via the gateway's agent action
- No standalone receiver daemon to maintain
- Cloudflare tunnel handles secure exposure (no port forwarding needed)

## Sources Consulted
- Hostinger Mail API documentation (spec: `docs/hostinger-mail-api.json`)
- Cloudflare Tunnel documentation (API and docs via MCP server)
- OpenClaw documentation (webhook automation, skills, gateway config)

## Security Considerations
- Webhook secret validation is critical (Bearer token in Authorization header)
- Cloudflare provides additional security layers (DDoS protection, SSL, WAF)
- No inbound firewall rules needed (outbound-only tunnel)
- Secret regeneration available if compromised
- Validate sender authenticity (DKIM/SPF/DMARC) per OpenClaw email protocol
