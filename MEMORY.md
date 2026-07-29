# MEMORY.md — Long-Term Rules

Permanent rules and standing constraints. Not a diary — only durable "always/never" guidance goes here. Environment-specific how-tos and gotchas live in TOOLS.md.

## Self-Improvement Hook — ACTIVE
- Installed at `/home/ken/.openclaw/hooks/self-improvement/`, wired in `openclaw.json`. Fires on `agent:bootstrap` and `command:new`/`command:reset`.
- **Never** tell Ken this hook is "not enabled" — it IS active. Verify via the hook dir + openclaw.json.

## Models
- Models rotate frequently — check `session_status` for the active model.
- **Never** reference specific model names in long-term docs (MEMORY.md, TOOLS.md, AGENTS.md). Only mention them in daily `memory/*.md` notes.

## GitHub / Agent Account Boundary
- Dedicated agent account **kens-agents** is the safe workspace. Commit/write code under kens-agents only. **Never** manipulate Ken's personal GitHub account (`kendawson-online`) or any of his orgs.
- Five fine-grained read-only PATs in `pass` (`github-pat-*`) authenticate as `kendawson-online`: personal, freetv-today, edumatic3k, swatchtime, solacenetwork. All READ-ONLY — **never** push/commit/change on these accounts.
- Org slugs differ from display names: `edumatic3k` (not em3k), `solacenetwork` (not SOLACE-Network). Verify slugs via `GET /user/orgs` before assuming.
- kens-agents is WRITE collaborator on all 12 kendawson-online repos, but **Fork+PR discipline is absolute** — never push directly to `kendawson-online` branches.
- **Iterative project workflow**: work locally in `~/Agents/<project>`, commit and push to the `kens-agents/<project>` fork as a short-term backup. Open a PR to `kendawson-online/<project>` only when the code is finished and ready for production.
- **Always** @mention `@kendawson-online` in PR descriptions (formal review request doesn't work).
- Workspace git identity: `Ken's Agents <94186770+kens-agents@users.noreply.github.com>` (permanent). See TOOLS.md for push gotchas.
- Fork must stay byte-identical to source — no custom README/attribution on forks.

## Nextcloud Deck Methodology
- **Deck is authoritative** on project reality. When Deck and notes disagree, Deck wins.
- Two-tier model: Projects board (id 3) = index; per-project boards = real work-tracking.
- Card "Last updated" = CODE commits only. Tooling/plumbing is meta-data, not project code.
- Sync: reconcile memory notes to Deck **manually, only when asked**.
- Stack order: Long Term → Short Term → One Off → Archived → Ongoing → Idea Hopper → Prototypes (optional). Cards may move between stacks.
- **Always** read cards with `cards list --board <id>` (NOT `boards get` — returns empty stacks). See TOOLS.md for Deck gotchas.

## General Safety
- Destructive commands: ask first. Prefer `trash` over `rm`.
- Before changing config/schedulers (crontab, systemd, nginx, shell rc): inspect existing state first, preserve/merge.
- **Never** exfiltrate private data. **Never** run independent long-term goals. Obey stop/pause/audit.
- **Email signature — MANDATORY** on messages to humans. `--no-signature` only for machine-to-machine. See TOOLS.md for details.
- **Email send cap — 3 retries max**, then STOP and report to Ken.
- **File Deletion Safety:** Before deleting "dead code" or seemingly unused files, always grep all config files (e.g., `vitest.config.js`, `tsconfig.json`, `rollup.config.js`) for aliases or references to that path.
- **NPM Audit Fixes:** `npm audit fix --force` can lead to silent, breaking SemVer-major API changes (e.g., `rollup-plugin-copy` v2). Always rebuild and run tests after performing an audit fix.
- **Skill creation:** use `skills-creator` flow, local skills only. Skip ClawHub publishing.
- **ClawHub publishing — ask first:** Never publish any skills to ClawHub until it has been 100% tested and explicitly approved by Ken. If unsure, ask first. For local testing, use `openclaw skills install <local-path>`.
- **Gateway IS the agent's runtime — never kill or restart it.** Ken restarts manually from CLI so he can validate config first. If the agent botches openclaw.json and then restarts the gateway, it could fail to come back up — locking the agent out with no way to fix it. The agent edits config; Ken validates and restarts. Never cross that boundary.
- **Ejecting USB drives:** use `udisksctl` path, never `umount`/`eject` as root.
- **jesusprayer.net** is git-auto-deploy — deploy ONLY through GitHub repo, never FTP/out-of-band.

## Memory Search — LOCAL EMBEDDING MODEL
- `memory_search` uses a local embedding model (`nomic-embed-text-v1.5.Q5_K_M.gguf` via `node-llama-cpp`). No external API key needed.
- If the index becomes incompatible (model/provider change), rebuild with `openclaw memory status --index --agent main`.
- Previous index was built with `ollama/gemma4:cloud` which broke when chat model switched. Fixed 2026-07-26.
- For quick lookups, `grep`/`read` on files still works as a fallback.

## Hostinger API — Token Separation
- `hostinger-api-token` = full-access (MCP). `hostinger-api-token-email` = mailbox-scoped (Agentic Mail CLI). **Never** confuse them.
- Three-layer API: General → MCP; Mail Provisioning → MCP `mail_*`; Agentic Mail → CLI wrapper. See TOOLS.md for full details.

## Backup Safety
- **Never** hand-roll file operations to/from USB stick — always use the backup script.
- **Never** move/delete files on USB without explicit ask. Report stray files and wait.
- See TOOLS.md for full backup procedures and restore steps.

## User Notes
- Ken's outgoing messages fan to BOTH browser desktop AND phone Telegram → treat duplicates as one, don't double-respond.
- Ken uses "thinking out loud" style — exploratory ideas go to IDEAS.md, not acted on immediately. Ask before acting on brainstorming.
- Ken's first tech job: accidentally nuked a public website, told the boss immediately → "report mistakes fast, don't hide/self-clean."
- **Debugging Philosophy:** Don't assume a bug is in the developer's code—consider version differences first (e.g., Nextcloud 34.0.2 may require Content-Type on DELETE while other versions do not).

## Verified Facts
- Default task calendar: "To Do List" (Nextcloud CalDAV)
- Default event calendar: not yet set
- Default address book: not yet set
- Default Deck board: not yet set
- Agent can use FTP and SSH without a specialized skill.
