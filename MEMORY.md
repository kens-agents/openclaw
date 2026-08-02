# MEMORY.md — Long-Term Rules

Durable non-profile facts and standing decisions. Not a diary — concise rules only. For how-tos, see `TOOLS.md`. For workflow and behavior, see `AGENTS.md`. For user preferences and profile, see `USER.md`.

## Self-Improvement Hook — ACTIVE
- Installed at `/home/ken/.openclaw/hooks/self-improvement/`, wired in `openclaw.json`. Fires on `agent:bootstrap` and `command:new`/`command:reset`.
- **Never** tell Ken this hook is "not enabled" — it IS active. Verify via the hook dir + `openclaw.json`.

## Memory Search
- `memory_search` uses a local embedding model. No external API key needed. See `docs/memory/memory-search.md`.
- Rebuild the index after a model/provider change: `openclaw memory status --index --agent main`.
- Occasionally needs `openclaw memory index --force` to fully rebuild the index if it gets stale or corrupted.
- **Full rebuild** (switching embedding model or quantization) takes a while; **refresh** (same model, just updating) is fast — seconds.
- Use `openclaw memory status` to check the current state of the local memory search.
- CLI search: `openclaw memory search "query"` — allows searching memory from the command line.

## Gateway Runtime — Never Restart
- **Never** start, stop, or restart the OpenClaw gateway on your own. Only a human user should do this. The agent may edit config, but Ken validates and restarts. This is already in AGENTS.md Red Lines but bears repeating here as a standing rule.

## Hostinger Shared Hosting — SSH Boundaries
- **Never SSH to the Hostinger server or copy files to/from it without explicit permission from Ken.** If Ken asks, it's fine — but don't do it on your own.
- SSH access is locked down to Ken's user directory. The agent does **not** have access to server or OS-level resources.
- **Only access the directory of the site we are working on** (e.g., `~/domains/pm.kendawson.cloud/public_html/`).
- **Do not** probe the server for resources, write to system locations like `/tmp`, or attempt anything outside the user directory.
- **Local machine (`~/Agents/`) vs. Hostinger server:** Local machine is for testing and development — full access within `~/Agents/`, no permission needed. System-level commands (OS, packages, services, gateway) still require asking. Hostinger server is for production deployment only — always ask first.

## Deck Date Sync
- When Ken says "update dates in Nextcloud Deck" or similar, use the `deck-date-sync` skill (local, not ClawHub).
- Always read the skill's SKILL.md before running — don't assume you remember the procedure.
- GitHub is source of truth; code commits only; confirm before updating.

## Skill Development & ClawHub
- **Self-Contained Skills:** Each generated skill must include its own `SKILL.md` and a local `reference.json` to ensure it is queryable by `slug` and `category`.
- **ClawHub Indexing:** New skills may return "not found" at their canonical URLs for several hours after publishing; visibility on the "New" tab is the primary indicator of successful hourly batch processing.

## Pushup Manager — Deployment Workflow
Standard loop for any change to the Pushup Manager stack:
1. **Tooling First:** Create/test deployment scripts locally.
2. **Local Dev:** Develop, fix, and test features in `~/Agents/`.
3. **Production Test:** Deploy via script and verify on `pm.kendawson.cloud`.
4. **Script Iteration:** If deploy fails, fix the *script* (tooling) first, then the app.
5. **Document:** Update READMEs, `.learnings/`, and daily notes.

This ensures deployment tooling improves in parallel with the application code.
