# scripts/

Reusable utility scripts, organized by domain. Each subfolder is self-contained
with its own script(s), data files, and a README documenting specifics.

## Index

| Folder | Purpose |
|--------|---------|
| `backup/usb/` | USB thumb drive full backup — disaster recovery, restore steps |
| `backup/github/` | Hourly GitHub brain-repo sync — safety net for workspace |
| `backup/packages.txt` | Reinstallable global packages reference for disaster recovery |
| `hostinger/` | Hostinger official MCP server + Agentic Mail CLI wrapper |
| `hostinger/email-api/` | Agentic Mail CLI — read/send/search/move/delete for agents@ mailbox |
| `ssh_hostinger.py` | Run a command on Hostinger shared server via pexpect SSH |
| `scp_hostinger.py` | SCP files to/from Hostinger shared server via pexpect |
| `memory/` | Memory maintenance — scan, promote, and archive learnings |
| `text-formatter/` | Shell-safe multi-line text formatting for CLI consumption |

## Conventions

- One subfolder per domain.
- Each subfolder has a `README.md` with usage details and flags.
- Each subfolder owns its script(s) and any local data/cache files.
- Scripts should be safe to run on a schedule (fetch once, cache locally).
- Prefer caching + on-demand reads over live fetches in chat.

## Also see

- **Weather/forecast scripts** live in the skill directory:
  `skills/10day-forecast/` (fetch.py + cached JSON). Not in `scripts/`.
