# Hostinger Skill Quickstart

## Setup
Ensure the `hostinger-api` MCP server is registered and tokens are available:

```bash
openclaw mcp list
pass show hostinger-api-token
pass show hostinger-api-token-email
```

Or run the setup script:
```bash
cd skills/hostinger
python3 setup.py
```

## Basic Usage

### List Domains
```bash
hostinger domains list
```

### Check Domain Availability
```bash
hostinger domains check-availability --domain example.com
```

### Check Email Inbox
```bash
python3 scripts/mail/hostinger_mail.py messages list --folder "Inbox"
```

### List Mailboxes
```bash
hostinger mail list-mailboxes --order-id 12345
```

### Create WHOIS Profile
```bash
hostinger whois create --name "John Doe" --email "john@example.com" --country US
```

### Secure File Transfer (SCP)
```bash
hostinger files scp --site kendawson.cloud --local-file ./config.php --remote-path /public_html/config.php
```

## Safety Notes
- All write operations require confirmation
- SSH/SCP restricted to known directories only (`~/domains/*`)
- Mail operations use dedicated CLI wrapper with token validation
- Never confuse full-access token with mailbox-scoped token
