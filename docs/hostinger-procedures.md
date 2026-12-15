# Hostinger Procedures

All Hostinger tooling is consolidated into a self-contained skill:
`skills/hostinger/`. To check email, list domains, register WHOIS profiles,
manage DNS, or securely transfer files, use the **hostinger skill** — it maps
intent to action and dispatches to the appropriate scripts automatically.

- See `skills/hostinger/SKILL.md` for full tool inventory and usage.
- **Host:** `212.85.28.142`, Port: `65002`, User: `u910342463`
- **Boundaries:** Only access the directory of the site we're working on.
- **Auth:** `pass show hostinger-api-token-email` for mail; `pass show hostinger-api-token` for MCP server. Never confuse the two.
- **Safety:** 3-retry send cap, 15-min duplicate cooldown, mandatory signature (enforced in the skill's mail CLI).
- **GPG keyring check:** `check_email.py` pre-checks GPG unlock status via `pass show test/secret` before attempting mail access. If the keyring is locked (auto-locks after 24h), the script exits early with `GPG keyring is locked. Email check couldn't proceed.` and exit code 1, rather than failing with a cryptic mail-CLI auth error.

## Webhook Troubleshooting

When the Agentic Mail webhook pipeline fails (emails arrive in Hostinger inbox but no webhook-triggered processing or Telegram notifications), see [Webhook Troubleshooting Guide](webhook-troubleshooting.md) for a structured approach.

### Current Status (2026-11-23)

- Webhook was **paused** — fixed by calling `update_webhook` with `status: "active"` via the `hostinger_mail_api` Python package in the skill's `.venv`
- Auth token verified working (HTTP 200 on test POST)
- End-to-end test passed — test email delivered, processed, and Telegram notification received
- **State file issue discovered:** `check_email.py` maintains a `seen_uids` cache that can suppress new messages if the script is run manually before the webhook triggers. Reset with: `echo '{"seen_uids": [], "unseen_count": 0, "last_run": null}' > /home/ken/.cache/openclaw/hostinger/hostinger_email_state.json`
- See [Webhook Troubleshooting Guide](webhook-troubleshooting.md) for the full procedure

1. Check the Hostinger Mailbox (Agentic Mail API access)
2. Check the Webhook status (paused/active/disabled)
3. Check the Cloudflare Tunnel connectivity
4. Check Gateway webhook auth token matching
5. Test the Agent (`check_email.py`) end-to-end