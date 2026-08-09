# hostinger_mail.py — CLI wrapper for Hostinger Mail API (Agentic Mail)

Part of the unified `hostinger` skill (https://github.com/hostinger/api-mcp-server for MCP server).

## Usage

```bash
python3 hostinger_mail.py --help
```

## Companion Scripts
- `check_email.py` — Checks mailbox for unseen messages and reports new ones (cron-compatible)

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
