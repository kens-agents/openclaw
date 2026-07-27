# scripts/backup/

Backup and disaster recovery tooling, split by target.

## Subfolders

| Folder | Purpose |
|--------|---------|
| `usb/` | USB thumb drive full backup — see `usb/README.md` for details, restore steps, and log format |
| `github/` | Hourly GitHub brain-repo sync — see `github/README.md` |

## Other files

| File | Purpose |
|------|---------|
| `packages.txt` | Reinstallable global packages reference for disaster recovery (npm-global + Python venv version pins) |

## Conventions

- Each backup target has its own subfolder with a README.
- Backup scripts default to safe/preview mode (dry-run) — real runs require an explicit flag.
