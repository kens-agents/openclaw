# Nextcloud Deck Methodology

Workspace reference guide for Nextcloud Deck conventions. For behavioral rules, see [MEMORY.md](../MEMORY.md); for command usage, see the `## Tools` section of [AGENTS.md](../AGENTS.md).

## Two-Tier Model

- **Projects board** (ID 3) serves as the **high-level index** for all active projects
- Each project has its **own dedicated board** for real work-tracking
- Projects board cards link to per-project boards via:
  ```markdown
  ## Project Title
  [Project board: Board Name (Deck)](https://nextcloud.kendawson.cloud/apps/deck/#/board/9)
  ```

## Default Column Structure

Standard columns for all project boards:

| Position | Name          | Purpose |
|----------|---------------|---------|
| 0        | Backlog       | Pending work |
| 1        | To Do         | Ready for work |
| 2        | In Progress   | Active work (WIP-limited) |
| 3        | Needs Review  | Awaiting Ken's sign-off |
| 4        | Done          | Completed work |

*Existing boards with custom columns should be mapped to this structure*

## Stack Order (Project Lifecycle)

The Projects board uses these stacks in order:

1. **Long Term** → Strategic initiatives
2. **Short Term** → Current focus (next 2 weeks)
3. **One Off** → Singular tasks
4. **Archived** → Completed projects
5. **Ongoing** → Maintained projects
6. **Idea Hopper** → Concepts needing validation
7. **Prototypes** → Optional UI/UX experiments (added 2026-07-19)

> **Note**: Prototypes sits *after* Idea Hopper but *before* full project status. Not every idea gets a prototype.

## Display Name Rules

- Use **CamelCase/Initial Caps** for board titles (e.g., `FreeTV Server`, `EM3K Viewer`)
- Expand ambiguous names: `jp` → Jesus Prayer, `js-experiments` → JS Experiments
- GitHub **repo names stay lowercase** in links (e.g., `github.com/kendawson-online/jp`)

## Card Description Template

```markdown
## <Display Name>

<One-line description>

GitHub: <repo URL>
Project board: <Board Name> (Deck) — <board URL>
```

## Agent→Ken Workflow

1. Code work happens in `kens-agents` fork
2. Finishes in **Needs Review** column
3. Awaits Ken's sign-off (via @mention in PR)
4. **Deck is authoritative** — when Deck and notes disagree, Deck wins

## Critical Command Usage

- **Read cards** with:
  ```bash
  cards list --board <id>
  ```
  *Never use `boards get` — returns false-empty stacks (0 cards)*

- **Create/edit cards** with multi-line descriptions — use the `format` tool:
  ```bash
  # Write markdown to a temp file, then pass through format
  node scripts/nextcloud.js cards create \
    --board <id> --stack <stack-id> --title "Card Title" \\n    --description "$(format /tmp/desc.md)"
  ```
  The double quotes around `$(...)` are **required** — without them the shell
  word-splits and you get only the first line.

- **Edit cards** requires explicit stack ID:
  ```bash
  cards edit --board <id> --card <id> --stack <stack-id> --description "$(format /tmp/desc.md)"
  ```
  *Get stack ID first via `cards list`*

- **Never** pass multi-line content directly in shell quoting — it breaks.
  Always use `format` with a temp file. See `format-tool.md` for details.

## Last Updated Rule

- **Only update** when actual code commits land in the repo
- Tooling/plumbing work is **metadata**, not project code
- If unsure whether work qualifies as "code", ask Ken

---
*For operational commands, see the `## Tools` section of [AGENTS.md](../AGENTS.md). Behavioral rules live in [MEMORY.md](../MEMORY.md).*