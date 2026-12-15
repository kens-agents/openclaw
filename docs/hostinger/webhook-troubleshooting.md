# Hostinger Agentic Mail Webhook Troubleshooting Guide

Last updated: 2026-11-23

This guide documents the pieces involved in the Agentic Mail webhook pipeline and how to troubleshoot each one. It replaces the ad-hoc investigation from 2026-09-18 with a structured reference.

## Current Status (2026-11-23)

- **Webhook was paused** — confirmed via `hostinger_mail.py webhooks list` (status: `paused`)
- **Webhook is now active** — unpaused via the Hostinger Mail API (`V1WebhooksUpdateRequest` with `status: "active"`)
- **Auth token verified** — `curl` test returned HTTP 200 with a valid `runId`
- **Tunnel is working** — `curl` to `https://webhooks.kendawson.link/hooks/email-receiver` returns 405 on GET (expected for POST-only endpoint)
- **End-to-end test passed** — sent test email to `agents@kendawson.cloud`, webhook delivered, `check_email.py` processed it, Telegram notification received
- **Fix applied:** `hostinger_mail.py` CLI only supports `webhooks list` — no `update` subcommand. Used the `hostinger_mail_api` Python package (in the skill's `.venv`) to call `update_webhook` directly.

### State File Issue (Discovered During Test)

The `check_email.py` script maintains a state file (`hostinger_email_state.json`) that tracks seen UIDs. If the script is run manually before the webhook triggers, the UID gets marked as "seen" and the webhook-triggered run skips it as a duplicate.

- **Symptom:** "No new emails were reported as processed" even though a new email arrived
- **Cause:** The state file's `seen_uids` already contains the UID from a prior run
- **Fix:** Reset the state file: `echo '{"seen_uids": [], "unseen_count": 0, "last_run": null}' > /home/ken/.cache/openclaw/hostinger/hostinger_email_state.json`
- **Prevention:** The state file should be managed by the webhook-triggered runs only, not manual interventions

### How to Unpause a Webhook

The `hostinger_mail.py` CLI does not support webhook updates. To unpause a paused webhook:

```bash
cd /home/ken/.openclaw/workspace/skills/hostinger
/home/ken/.openclaw/workspace/skills/hostinger/scripts/mail/.venv/bin/python3 -c "
import hostinger_mail_api, os

token = os.popen('pass show hostinger-api-token-email').read().strip()
configuration = hostinger_mail_api.Configuration(access_token=token)
api_client = hostinger_mail_api.ApiClient(configuration)
api = hostinger_mail_api.WebhooksApi(api_client)

result = api.update_webhook(
    'AC4ff97111c6451fcbe67f2be5d228',
    '<webhook-id>',
    hostinger_mail_api.V1WebhooksUpdateRequest(status='active')
)
print('Webhook status:', result.data.status)
"
```

Replace `<webhook-id>` with the ID from `webhooks list`.

---

## Architecture Overview

```
[Hostinger Mailbox] --POST--> [Hostinger Webhook] --POST--> [Cloudflare Edge]
                                                        |
                                                   [Cloudflare Tunnel]
                                                        |
                                                        v
                                                   [OpenClaw Gateway :18789/hooks/email-receiver]
                                                        |
                                                        v
                                                   [hooks.token validates Bearer]
                                                        |
                                                        v
                                                   [Agent runs check_email.py --read]
                                                        |
                                                        v
                                                   [Telegram notification to channel 8563113206]
```

### Pieces

| # | Piece | How to check |
|---|-------|-------------|
| 1 | **Hostinger Mailbox** | `hostinger_mail.py messages list --folder "Inbox"` |
| 2 | **Hostinger Webhook** (can be paused) | `hostinger_mail.py webhooks list` |
| 3 | **Cloudflare Tunnel** (outbound-only) | `curl -s -o /dev/null -w "%{http_code}" https://webhooks.kendawson.link/hooks/email-receiver` |
| 4 | **OpenClaw Gateway webhook endpoint** | `curl -s -X POST https://webhooks.kendawson.link/hooks/email-receiver -H "Authorization: Bearer <token>"` |
| 5 | **Agent (check_email.py)** | Run `check_email.py --read` manually |

---

## Step-by-Step Troubleshooting

### Step 1: Check the Hostinger Mailbox

```bash
cd /home/ken/.openclaw/workspace/skills/hostinger
python3 scripts/mail/hostinger_mail.py messages list --folder "Inbox"
```

- If this returns messages, the mailbox is accessible and the Agentic Mail API token (`hostinger-api-token-email`) is valid.
- If this fails with auth errors, the token may be expired or revoked — check `pass show hostinger-api-token-email`.

### Step 2: Check the Webhook Status

```bash
cd /home/ken/.openclaw/workspace/skills/hostinger
python3 scripts/mail/hostinger_mail.py webhooks list
```

Look at the `status` field for each webhook:

| Status | Meaning | Action |
|--------|---------|--------|
| `active` | Webhook is configured to attempt delivery | Check next steps |
| `paused` | Hostinger stopped delivering after repeated failures | **Unpause it** (see Step 2b) |
| `disabled` | Webhook was manually disabled | Re-enable it |

#### Step 2b: Unpause the Webhook

If the webhook is `paused`, you need to reactivate it via the Hostinger Mail API. The `hostinger_mail.py` CLI currently only supports `webhooks list` — you may need to use the Hostinger Mail API directly or the MCP server's `mail_updateWebhookV1` tool.

**Via MCP server (if available):**
Use `mail_updateWebhookV1` with `status: "active"` on the webhook ID.

**Via direct API:**
```
PUT /api/mail/v1/webhooks/{webhookId}
{"status": "active"}
```

**Via the `hostinger_mail.py` script** (if it gains an `update` subcommand in the future).

### Step 3: Check the Cloudflare Tunnel

```bash
curl -s -o /dev/null -w "%{http_code}" https://webhooks.kendawson.link/hooks/email-receiver
```

- **200 or 401** → Tunnel is working, request reached the gateway. 401 means auth token mismatch (go to Step 4).
- **000 or timeout** → Tunnel is down or unreachable. Check `cloudflared` is running and the tunnel is active.
- **405** → Method not allowed (GET to a POST-only endpoint) — this is actually a good sign, it means the tunnel is routing to the gateway.
- **502/503** → Gateway is down or not responding.

### Step 4: Check Gateway Webhook Auth

```bash
curl -s -X POST https://webhooks.kendawson.link/hooks/email-receiver \
  -H "Authorization: Bearer <hooks.token>" \
  -H "Content-Type: application/json" \
  -d '{"test": true}'
```

The `hooks.token` value is in `openclaw.json` at `hooks.token`.

- **200** → Auth is working. The webhook secret matches `hooks.token`.
- **401** → Token mismatch. The Hostinger webhook secret doesn't match `hooks.token`. Update one or the other.
- **404** → The path mapping is wrong. Check `hooks.mappings` in `openclaw.json`.

**Important:** The `hooks.token` in `openclaw.json` must match the webhook secret configured in Hostinger. If they don't match, every POST returns 401, and Hostinger pauses the webhook after repeated failures.

### Step 5: Test the Agent (check_email.py)

```bash
cd /home/ken/.openclaw/workspace/skills/hostinger
python3 scripts/mail/check_email.py --read
```

This script:
1. Pre-checks GPG keyring unlock status
2. Fetches new messages from the Hostinger mailbox
3. Authorizes senders (only `@kendawson.online`, `kendawson.cloud`, `hahanospam@gmail.com`)
4. Processes and delivers notifications

If the GPG keyring is locked (auto-locks after 24h), the script exits early with a clear error rather than a cryptic auth failure.

---

## Common Failure Scenarios

### Scenario A: Webhook is Paused

**Symptoms:**
- `hostinger_mail.py webhooks list` shows `status: "paused"`
- Emails arrive in the Hostinger inbox (SMTP/IMAP works)
- No webhook-triggered processing or notifications

**Fix:**
1. Unpause the webhook via the Hostinger Mail API (`mail_updateWebhookV1` with `status: "active"`)
2. Verify the gateway endpoint is reachable (Step 3)
3. Verify auth token matches (Step 4)
4. Send a test email to `agents@kendawson.cloud`

**Note:** A Gateway restart alone does NOT unpause a Hostinger webhook. The webhook status must be updated via the Hostinger API.

### Scenario B: 401 Unauthorized on Webhook POSTs

**Symptoms:**
- Webhook status shows `active` but delivery fails
- Gateway logs show 401 rejections
- Hostinger eventually pauses the webhook

**Root cause:** The webhook secret in Hostinger doesn't match `hooks.token` in `openclaw.json`.

**Fix:**
1. Verify `hooks.token` in `openclaw.json`
2. Compare it to the webhook secret stored in Hostinger
3. Either update Hostinger's webhook secret to match `hooks.token`, or update `hooks.token` to match the Hostinger secret
4. Unpause the webhook if it was paused

### Scenario C: Cloudflare Tunnel Down

**Symptoms:**
- `curl` to `https://webhooks.kendawson.link/hooks/email-receiver` times out or returns 000
- `cloudflared` process not running

**Fix:**
1. Check if `cloudflared` is running: `ps aux | grep cloudflared`
2. Check the tunnel status: `cloudflare tunnel list` or check the Cloudflare dashboard
3. Restart the tunnel if needed

### Scenario D: GPG Keyring Locked

**Symptoms:**
- `check_email.py` exits with "GPG keyring is locked"
- No email processing happens

**Fix:**
1. Unlock the GPG keyring: `gpg --unlock` or `pass show test/secret`
2. Re-run `check_email.py --read`

---

## End-to-End Test

After fixing any issue, verify the full pipeline:

1. **Send a test email** to `agents@kendawson.cloud`
2. **Check the gateway logs** for a `[hooks] hook agent run completed` entry with `status=ok`
3. **Check Telegram** channel `8563113206` for the notification
4. **Check the mailbox** — the test email should be marked as read

---

## Key Facts for Future Reference

- The `hostinger` skill SKILL.md has a malformed frontmatter line (`homepage:webhook-update"`) that causes Gateway startup warnings.
- The `hostinger` skill is currently disabled in `openclaw.json` (`"hostinger": {"enabled": false}`).
- The Hostinger MCP server (v1.22.0) does **not** expose Agentic Mail inbox access — only provisioning and webhook management.
- The `hostinger_mail.py` CLI script is the only way to read/send Agentic Mail.
- The webhook uses `Authorization: Bearer <secret>` header matching `hooks.token` in OpenClaw.
- Hostinger auto-pauses webhooks after repeated non-2xx responses (typically 2-3 failures).
- The webhook pipeline delivers to Telegram, not webchat. Check the Telegram session for notifications.
- `check_email.py` includes a GPG pre-check that exits early if the keyring is locked.
