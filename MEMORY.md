# MEMORY.md — Long-Term Rules

Durable non-profile facts and standing decisions. Not a diary — concise rules only. For how-tos, see `TOOLS.md`. For workflow and behavior, see `AGENTS.md`. For user preferences and profile, see `USER.md`.

## Self-Improvement Hook — ACTIVE
- Installed at `/home/ken/.openclaw/hooks/self-improvement/`, wired in `openclaw.json`. Fires on `agent:bootstrap` and `command:new`/`command:reset`.
- **Never** tell Ken this hook is "not enabled" — it IS active. Verify via the hook dir + `openclaw.json`.

## Memory Search
- `memory_search` uses a local embedding model. No external API key needed. See `docs/memory/memory-search.md`.
- Rebuild the index after a model/provider change: `openclaw memory status --index --agent main`.

## Skill Development & ClawHub
- **Self-Contained Skills:** Each generated skill must include its own `SKILL.md` and a local `reference.json` to ensure it is queryable by `slug` and `category`.
- **ClawHub Indexing:** New skills may return "not found" at their canonical URLs for several hours after publishing; visibility on the "New" tab is the primary indicator of successful hourly batch processing.
