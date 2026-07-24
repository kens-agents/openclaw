# scripts/email-api/

CLI wrapper for Hostinger Mail API (Agentic Mail). Sends and receives email
from `agents@kendawson.cloud` via the official Python SDK.

## Architecture

- **SDK**: `hostinger-mail-api` (official, pip-installed) — v1.15.0
- **Python venv**: `.venv/` (LMDE blocks system-wide pip; venv keeps deps isolated)
- **Auth**: Bearer token from `pass show hostinger-api-token-email`
- **Mailbox**: `agents@kendawson.cloud` (resource ID: `AC4ff97111c6451fcbe67f2be5d228`)
- **API base**: `https://api.mail.hostinger.com`

## Files

| File | Purpose |
|------|---------|
| `hostinger_mail.py` | CLI wrapper — the main tool. Same pattern as `scripts/nextcloud.js`. |
| `test_api.py` | Diagnostic script — verifies API connectivity, prints raw field names and response structure. Keep for troubleshooting. |
| `requirements.txt` | Python deps for the venv. |
| `.venv/` | Virtual environment (pip-installed SDK). NOT backed up to USB/GitHub. |

## Usage

All commands output JSON. Run from this directory using the venv Python:

```bash
# Account info (verify connection, list mailboxes)
.venv/bin/python3 hostinger_mail.py account

# List folders
.venv/bin/python3 hostinger_mail.py folders list

# List messages in INBOX
.venv/bin/python3 hostinger_mail.py messages list --folder INBOX

# List messages in a subfolder (Hostinger uses INBOX. prefix)
.venv/bin/python3 hostinger_mail.py messages list --folder INBOX.Sent

# Read message text (marks as seen)
.venv/bin/python3 hostinger_mail.py messages read --folder INBOX --uid 42

# Get full message metadata (does NOT mark as seen)
.venv/bin/python3 hostinger_mail.py messages get --folder INBOX --uid 42

# Search messages
.venv/bin/python3 hostinger_mail.py messages search --folder INBOX --from alice@example.com
.venv/bin/python3 hostinger_mail.py messages search --folder INBOX --subject "invoice"

# Send email
.venv/bin/python3 hostinger_mail.py messages send --to user@example.com --subject "Hi" --body "Hello"
.venv/bin/python3 hostinger_mail.py messages send --to a@example.com b@example.com --subject "Multi" --body "Test"

# Move messages (e.g., to Trash)
.venv/bin/python3 hostinger_mail.py messages move --folder INBOX --uid 42 --target INBOX.Trash

# Delete messages (PERMANENT — no Trash step)
.venv/bin/python3 hostinger_mail.py messages delete --folder INBOX --uid 42
.venv/bin/python3 hostinger_mail.py messages delete --folder INBOX.Trash --uid 42

# Update flags (mark seen, flagged, etc.)
.venv/bin/python3 hostinger_mail.py messages flags --folder INBOX --uid 42 --add seen
.venv/bin/python3 hostinger_mail.py messages flags --folder INBOX --uid 42 --remove flagged

# List webhooks
.venv/bin/python3 hostinger_mail.py webhooks list
```

## Hostinger IMAP namespace

All subfolders use the `INBOX.` prefix (same convention as the himalaya setup):
- `INBOX` (root inbox)
- `INBOX.Drafts`
- `INBOX.Junk`
- `INBOX.Sent`
- `INBOX.Trash`

## Diagnostic tool

`test_api.py` connects to the API and prints raw field names + response objects.
Useful for debugging when the SDK's field names differ from expectations:

```bash
.venv/bin/python3 test_api.py
```

## Credentials (pass)

| Entry | Purpose |
|-------|---------|
| `hostinger-api-token-email` | Agentic Mail API bearer token (scoped to this mailbox) |
| `hostinger-api-token` | **Different** — domains/portfolio MCP server. Do NOT use for email. |
| `email-user` | Mailbox login username (`agents@kendawson.cloud`) |
| `email-pass` | Mailbox login password (not used by API; for IMAP/SMTP if needed) |

## Safety rules

- **Send cap**: MAX 3 send attempts per email, then STOP and report. Prevents duplicate blasts.
- **Confirm before**: sending, deleting, or moving many messages.
- **Permanent deletes**: the API's `delete` is PERMANENT (no Trash). For safe deletion, move to `INBOX.Trash` first, then confirm before deleting from Trash.
