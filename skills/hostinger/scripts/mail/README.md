# hostinger_mail.py — CLI wrapper for Hostinger Mail API (Agentic Mail)

Part of the unified `hostinger` skill (https://github.com/hostinger/api-mcp-server for MCP server).

## Usage

```bash
python3 hostinger_mail.py --help
```

## Companion Scripts
- `check_email.py` — Checks mailbox for unseen messages and reports new ones (cron-compatible)

### GPG keyring unlock check

`check_email.py` begins by testing whether the GPG keyring is unlocked via `pass show test/secret`. If the keyring is locked (it auto-locks after 24 hours of inactivity) the script exits immediately with:

```
GPG keyring is locked. Email check couldn't proceed.
```

and exit code 1. This prevents the cron job from producing a confusing auth-failure traceback from the Mail CLI when the only real problem is that GPG needs unlocking. After you unlock the keyring interactively (`pass show test/secret` prompts for the GPG passphrase), the next 2-hour cron cycle will succeed automatically.

### Subcommands
- `account` — Get authenticated account info
- `folders list` — List folders
- `messages list` — List messages in a folder
- `messages read` — Read message text content (marks as seen)
- `messages get` — Get full message metadata
- `messages source` — Get raw message source (full MIME with headers)
- `messages send` — Send an email
- `messages delete` — Delete messages (permanent)
- `messages move` — Move messages to another folder
- `messages search` — Search messages in a folder
- `messages flags` — Update message flags
- `webhooks list` — List webhooks

## Authentication
Bearer token read from `pass show hostinger-api-token-email`.

## Environment
Requires a Python virtual environment at `.venv/` in this directory. Create it with:

```bash
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt
```

## Safety Rules
- 3-retry send cap
- 15-min duplicate cooldown
- Mandatory signature
- Uses mailbox-scoped token only (not full-access `hostinger-api-token`)
