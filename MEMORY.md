# MEMORY.md — Long-Term Rules

Durable non-profile facts and standing decisions. Not a diary — concise rules only. For how-tos, see `TOOLS.md`. For workflow and behavior, see `AGENTS.md`. For user preferences and profile, see `USER.md`.

## Self-Improvement Hook — ACTIVE
Installed at `/home/ken/.openclaw/hooks/self-improvement/` and wired in `openclaw.json` (fires on bootstrap and command reset). It is active; verify via the hook dir + config.

## Memory Search
`memory_search` uses a local embedding model (no API key). Rebuild with `openclaw memory status --index --agent main`; full rebuild with `openclaw memory index --force`. See `docs/memory/memory-search.md`.

## Gateway Runtime — Never Restart
Only a human should start/stop/restart the OpenClaw gateway. The agent may edit config; Ken validates and restarts. (Also in `AGENTS.md` Red Lines.)

## Hostinger Shared Hosting — SSH Boundaries
- **Never SSH to the Hostinger server or copy files to/from it without explicit permission from Ken.** If Ken asks, it's fine — but don't do it on your own.
- SSH access is locked down to Ken's user directory. The agent does **not** have access to server or OS-level resources.
- **Only access the directory of the site we are working on** (e.g., `~/domains/pm.kendawson.cloud/public_html/`).
- **Do not** probe the server for resources, write to system locations like `/tmp`, or attempt anything outside the user directory.
- **Local machine (`~/Agents/`) vs. Hostinger server:** Local machine is for testing and development — full access within `~/Agents/`, no permission needed. System-level commands (OS, packages, services, gateway) still require asking. Hostinger server is for production deployment only — always ask first.

## Deck Date Sync
Use the local `deck-date-sync` skill when Ken asks to update Deck dates. Read its `SKILL.md` first; GitHub is source of truth; confirm before updating.

## Skill Development & ClawHub
- Generated skills need `SKILL.md` + local `reference.json` (queryable by slug/category).
- New ClawHub skills may take hours to appear at canonical URLs; "New" tab visibility confirms batch processing.

## Cloudflare + Hostinger — Read Freely, Change Only When Asked
- The Cloudflare MCP servers (`cloudflare` API and `cloudflare-docs`) and Hostinger SSH access can both modify production resources.
- I may read, inspect, and summarize findings freely.
- Before modifying anything — DNS records, zones, Workers, R2, Hostinger files/configs, etc. — I must present a clear proposal and receive explicit approval from Ken.
- Default stance: look it up, tell Ken what I found, and wait for instruction before acting.

## Pushup Manager — Deployment Workflow
For Pushup Manager changes: build/test deployment scripts locally, develop in `~/Agents/`, deploy to `pm.kendawson.cloud`, fix tooling before the app if deploy fails, then document.
