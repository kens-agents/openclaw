# Hostinger Skill Scripts

Helper scripts for the hostinger skill, organized by subsystem:

## Directory Structure

| File | Purpose |
|------|---------|
| `mail/hostinger_mail.py` | Agentic Mail CLI wrapper for mailbox operations |
| `mail/hostinger-mail-api.json` | Mail API OpenAPI spec |
| `mail/requirements.txt` | Python dependencies |
| `mail/.venv/` | Virtual environment (auto-created by `setup.py`) |
| `ssh_hostinger.py` | Controlled SSH access to Hostinger server |
| `scp_hostinger.py` | Controlled SCP file transfer to/from Hostinger |

## Usage

### Mail Operations
```bash
# Activate venv
source ~/.openclaw/workspace/skills/hostinger/scripts/mail/.venv/bin/activate

# List recent messages
python ~/.openclaw/workspace/skills/hostinger/scripts/mail/hostinger_mail.py messages list --folder "Inbox"

# Send an email
python ~/.openclaw/workspace/skills/hostinger/scripts/mail/hostinger_mail.py messages send --to "ken@kendawson.online" --subject "Test" --body "Hello"
```

### SSH/SCP
```bash
# SSH (requires explicit permission)
python ~/.openclaw/workspace/skills/hostinger/scripts/ssh_hostinger.py --site kendawson.cloud --command "ls -la"

# SCP transfer
python ~/.openclaw/workspace/skills/hostinger/scripts/scp_hostinger.py --site kendawson.cloud --local-file ./file.txt --remote-path /public_html/file.txt

# SCP transfer back
python ~/.openclaw/workspace/skills/hostinger/scripts/scp_hostinger.py --site kendawson.cloud --remote-file /public_html/config.php --local-file ./config.php
```
