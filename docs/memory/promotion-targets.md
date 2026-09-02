# Memory Promotion Targets

When a learning, error, or correction proves broadly applicable, promote it
to the appropriate workspace file. Keep each file focused on its role.

## Target matrix

| Learning type | Promote to | Example |
|---------------|------------|---------|
| Durable standing fact or "always/never" rule | `MEMORY.md` | "Gateway IS the agent's runtime — never kill or restart it." |
| Workflow, process, or account-boundary rule | `AGENTS.md` | "Fork+PR discipline is absolute — never push to `kendawson-online` branches." |
| Environment-specific tool how-to or gotcha | `## Tools` section of `AGENTS.md` | "`npm audit fix --force` can introduce SemVer-major breaking changes." |
| Personality, communication style, or behavioral principle | `SOUL.md` | "Be genuinely helpful, not performatively helpful." |
| User preference, profile fact, or verified personal detail | `USER.md` | "Ken prefers concise progress updates during implementation work." |
| Detailed reference or long-form documentation | `docs/` | "Memory search uses a local embedding model ..." |

## When to promote

Promote when a pattern is **proven** — it has recurred, caused real friction, or
been explicitly confirmed by Ken. One-off observations stay in `.learnings/`
or `memory/YYYY-MM-DD.md`.

## How to promote

1. Identify the right target file using the matrix above.
2. Distill the learning into a concise, self-contained rule or fact.
3. Place it in the correct section. Create a new section if needed.
4. Update the original `.learnings/` entry:
   - Change `Status: pending` → `Status: promoted`
   - Add `Promoted: <target-file>`
5. Run the archiver to move stale entries to `memory/archives/`:

   ```bash
   python3 scripts/memory/archive_cleanups.py --days 30 --no-dry-run
   ```

## Where details go

Keep the top-level context files compact. If a rule needs background,
examples, or a long explanation, put the detail in `docs/` and link to it from
the context file.

- `MEMORY.md` → one-line rule + optional link to `docs/`
- `AGENTS.md` → workflow rule + optional link to `docs/`
- `## Tools` section of `AGENTS.md` → pointer + link to full guide in `docs/`
- `USER.md` → directive + optional anecdote or note

## Avoid

- Duplicating the same rule across multiple files.
- Appending contradictory entries. Supersede in place instead.
- Turning `MEMORY.md` into a diary or transcript archive.
- Promoting raw `.learnings/` text without distilling it first.
