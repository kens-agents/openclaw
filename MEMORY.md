# MEMORY.md — Long-Term Rules

Permanent rules and standing constraints. Not a diary — only durable "always/never" guidance goes here.

## Self-Improvement Hook — ACTIVE
- Installed at `/home/ken/.openclaw/hooks/self-improvement/`, wired in `/home/ken/.openclaw/openclaw.json` (`hooks.enabled: true` + `load.extraDirs: ['~/.openclaw/hooks']`). Fires on `agent:bootstrap` and `command:new`/`command:reset`.
- **Correction:** never tell Ken this hook is "not enabled" — it IS active. Verify via the hook dir + openclaw.json.
- The workspace `openclaw.json` does NOT exist; runtime config is at `/home/ken/.openclaw/openclaw.json` (excluded from backups).

## Models
- **`ollama/gemma4:cloud`** = permanent model. All cron jobs run on this.
- **`modelstudio/qwen3.7-plus`** = 90-day free trial (temporary). Not used by crons.

## GitHub / Agent Account Boundary
- Dedicated agent account **kens-agents** is the safe workspace. Commit/write code under kens-agents only. **Never** manipulate Ken's personal GitHub account (`kendawson-online`) or any of his orgs.
- Five fine-grained read-only PATs in `pass` (`github-pat-*`) authenticate as `kendawson-online`: personal (+13 repos), freetv-today (+8), edumatic3k (+4), swatchtime (+10), solacenetwork (+2). All READ-ONLY (`Contents: Read` + `Metadata: Read`). Never push/commit/change on these accounts.
- Org slugs differ from display names: `edumatic3k` (not em3k), `solacenetwork` (not SOLACE-Network). Always verify slugs via `GET /user/orgs` before assuming 0 repos.
- kens-agents is WRITE collaborator on all 12 kendawson-online repos (but Fork+PR discipline remains absolute — NEVER push directly to kendawson-online branches, even though free-plan allows it on private repos).
- When opening a PR, **always include `@mention` of `@kendawson-online`** in description (formal review request doesn't work — owner cannot review their own repo).
- Workspace git identity: `Ken's Agents <94186770+kens-agents@users.noreply.github.com>` (noreply). Permanent.
- Fork must stay byte-identical to source — no custom README/attribution notes on forks.

## Nextcloud Deck Methodology
- **Deck is authoritative** on project reality. When Deck and my notes disagree, Deck wins.
- Two-tier model: Projects board (id 3) = index; per-project boards = real work-tracking.
- Deck card "Last updated" = CODE commits only. Tooling/plumbing/session work is meta-data, NOT project code.
- Sync behavior: reconcile memory notes to Deck **manually, only when you ask**.
- Stack order: Long Term → Short Term → One Off → Archived → Ongoing → Idea Hopper → **Prototypes** (optional, for UI/UX explorations and PoCs). Cards may move between stacks.
- Read cards with `cards list --board <id>` (NOT `boards get` — returns empty stacks). See TOOLS.md + `.learnings/ERRORS.md`.

## Backup Procedures
### USB thumb drive (full restore)
- Script: `scripts/backup/usb/openclaw_backup.py`. Manifest: `scripts/backup/usb/backup-manifest.json`. Archives to `<drive>/openclaw-backups/openclaw-backup-<ts>.tar.gz`. Encrypted config: `home/ken/.openclaw/openclaw.json.gpg`.
- **Log file:** `scripts/backup/usb/backup_log.jsonl` (JSON Lines, append-only). Each run logs `backup_start`, `backup_complete`, `source_missing`, `rotate_delete`, etc. with timestamps. To check backup status/history, read this file — do NOT re-scan the USB drive manually.
- **NEVER hand-roll rsync/cp/mv to/from stick** — always use the script.
- **NEVER move/delete files on the stick without explicit ask.** If stray files appear, report and wait.
- Restore: untar `workspace/` → `gpg -d openclaw.json.gpg > ~/.openclaw/openclaw.json` → restore `pass` store + `startup-gpg.sh`. (Himalaya config preserved but deprecated — see TOOLS.md.)
- Eject: `udisksctl unmount -b /dev/sdb1 && udisksctl power-off -b /dev/sdb1`.
 
## User History
- Ken's first tech job: accidentally nuked a public website, told the boss immediately, boss fixed it + thanked him. Reinforces "report mistakes fast, don't hide/self-clean."
 
### GitHub backup (offsite, no secrets)
- Repo: `kens-agents/openclaw-workspace` (private). Hourly cron (`hourly-github-backup`, :05 past each hour) auto-commits+pushes. Silent unless it FAILS.
- On request: `git add -A && git commit -m "..." && git push origin master`. No PRs.

## General Safety
- Destructive commands: ask first. Prefer `trash` over `rm`.
- Before changing config/schedulers (crontab, systemd, nginx, shell rc): inspect existing state first, preserve/merge.
- Don't exfiltrate private data. Don't run independent long-term goals. Obey stop/pause/audit.
- **Email signature — MANDATORY:** every outgoing message sent via the Hostinger Mail API must append `signature.txt`. This gives humans a way to contact Ken (`help@kendawson.online`) about problems instead of communicating with the agent. `--no-signature` is for edge cases only (system notifications) — never skip it on messages to real people.
- **Email send cap — 3 retries max:** if a send fails, retry up to 3 times with backoff (2s, 4s), then STOP and report to Ken. Never loop infinitely.
- **Email duplicate cooldown — 15 minutes:** the same message (same recipients + subject) cannot be sent more than once within 15 minutes. Prevents duplicate-blast loops where thousands of emails go out.
- **Skill creation:** use `skills-creator` flow, skip `skill_workshop` + publishing. Local skills only — ignore all ClawHub packaging instructions.
- **Gateway IS the agent's runtime — never kill it.** If it hangs, let it time out or escalate to Ken.
- **Ejecting USB drives:** use `udisksctl` path, never `umount`/`eject` as root.
- **Jesus Prayer site (jesusprayer.net)** is git-auto-deploy — deploy ONLY through GitHub repo, never FTP/out-of-band.
- **Skill creation — use `skills-creator`, skip `skill_workshop` + publishing.** Local skills only.

## Verified Facts
- Agent can use FTP and SSH without a specialized skill.

## User Notes
- Ken's outgoing messages fan to BOTH browser desktop session AND phone Telegram → treat duplicates as one, don't double-respond.
- Ken uses "thinking out loud" style — exploratory ideas go to IDEAS.md, not acted on immediately. Ask before acting on brainstorming.
