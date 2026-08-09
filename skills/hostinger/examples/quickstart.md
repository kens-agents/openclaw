# Hostinger Skill Quickstart

## Setup
Ensure the `hostinger-api` MCP server is registered and tokens are available:
```bash
openclaw mcp list
pass show hostinger-api-token
pass show hostinger-api-token-email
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

### List Mailboxes
```bash
hostinger mail list-mailboxes --order-id 12345
```

### Create WHOIS Profile
```bash
hostinger whois create --name "John Doe" --email john@example.com --country US
```

### Controlled SSH Access
```bash
hostinger files ssh --site kendawson.cloud --command "ls -la"
```

### Controlled SCP Transfer
```bash
hostinger files scp --site kendawson.cloud --local-file ./config.php --remote-path /public_html/config.php
```

## Safety Notes
- All write operations require confirmation
- SSH/SCP restricted to known directories only (`~/domains/*`)
- Mail operations use dedicated CLI wrapper with token validation