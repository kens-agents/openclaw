# scripts/backup/

Backs up the OpenClaw agent's restore-critical state to a removable drive.

## What it backs up

Driven by `backup-manifest.json`. Current sources:

- `/home/ken/.openclaw/workspace` — the agent "brain": memory, skills,
  scripts, AGENTS/SOUL/USER/MEMORY/TOOLS/IDENTITY/HEARTBEAT.md, etc.
  This is the restore target on a fresh OpenClaw install.
- `/home/ken/.openclaw/openclaw.json` — config. **GPG-encrypted** before
  archiving (it contains real tokens in plaintext on disk). Encrypted to
  Ken's Agents key `30CB52BC72FB61632EE227785C0CF94F171CA81D`.
- `/home/ken/.config/himalaya/config.toml` — working `nextcloud` mail config.
- `/home/ken/.password-store` — `pass` store (already GPG-encrypted at rest).
- `/home/ken/bin/startup-gpg.sh` — LMDE startup script that prompts for the
  GPG passphrase on boot; needed to re-enable `pass`/`gpg` after a fresh install.

## What it deliberately does NOT back up

- `~/.openclaw` bulk: `sessions/`, `cache/`, `logs/`, `media/`, `browser/`,
  `credentials/`, `state/` — all regenerable or irrelevant on a fresh install.
- The recovery model is: **fresh OpenClaw install → restore `workspace/` +
  decrypt `openclaw.json` + himalaya config + `pass` store.**

## How to run

```bash
# Safe preview — no files written:
python3 openclaw_backup.py

# Actually back up (requires a drive mounted under /media/ken/):
python3 openclaw_backup.py --run

# Choose a specific drive when several are mounted:
python3 openclaw_backup.py --run --drive MyDrive

# Custom log file path (or 'none' to disable file logging):
python3 openclaw_backup.py --run --log-file /path/to/backup_log.jsonl
python3 openclaw_backup.py --run --log-file none
```

The script auto-discovers a mounted drive under `/media/ken/`. If none or
several are found, it tells you. Archives are timestamped `.tar.gz` and copied
to `<drive>/openclaw-backups/`. Old archives are deleted oldest-first if the
drive is short on space.

## Restore (from the drive)

1. Fresh-install OpenClaw.
2. Restore the workspace:
   ```bash
   tar -xzf <drive>/openclaw-backups/openclaw-backup-<ts>.tar.gz -C /
   ```
   (this puts `/home/ken/.openclaw/workspace` back).
3. Decrypt and restore config:
   ```bash
   gpg -d <drive>/openclaw-backups/openclaw.json.gpg > /home/ken/.openclaw/openclaw.json
   ```
4. Restore himalaya config and `pass` store from the archive.
5. Put `startup-gpg.sh` back at `/home/ken/bin/` and make it executable.

## Notes

- `openclaw.json` on the drive is `.gpg` (encrypted) — never cleartext.
- The script defaults to `--dry-run`; real runs require `--run`.
- Audit lines are printed as JSON to stderr for logging.

## Backup Log

- **Log file:** `backup_log.jsonl` (JSON Lines format, one JSON record per line).
- **Location:** same directory as the script (`scripts/backup/usb/`).
- **Contents:** each backup run appends records for `backup_start`, `source_missing`, `rotate_delete`, `insufficient_space`, `dry_run_complete`, `no_drive`, and `backup_complete` events.
- **Fields:** `ts` (UTC ISO-8601), `event`, `actor`, plus context like `drive`, `dest`, `bytes`, `sources`, `archive`, etc.
- **Disable:** pass `--log-file none` to skip file logging (stderr output still happens).
- **Custom path:** pass `--log-file /path/to/file` to write elsewhere.
