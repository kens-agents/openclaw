# IDEA Manager

A structured command-line tool for managing ideas, learnings, and proposals in `IDEAS.md`. It prevents format drift, enforces consistent conventions, and provides both CLI and JSON input options for flexible usage.

## What It Does

- **Manages `IDEAS.md`**: A persistent file in the OpenClaw workspace that tracks ideas, bugs, features, and learnings over time.
- **Prevents format drift**: All entries are written through this tool, ensuring consistent structure and preventing manual edit errors.
- **Atomic writes**: Uses tempfile + atomic move to prevent corruption if a write is interrupted.
- **Duplicate prevention**: Checks for existing IDs before creating new entries.
- **Flexible input**: Supports both CLI flags (for interactive use) and JSON input (for scripting and programmatic use).
- **Schema validation**: When using JSON input, validates that both `id` and `title` fields are present; well-formed JSON that doesn't match this schema is rejected with a clear error message.

## File Modified

- **`IDEAS.md`**: The main ideas file where all entries are stored. It is auto-created on first run and lives in the workspace root. It is gitignored (not tracked in git), so each user gets their own fresh file. Each entry uses a consistent markdown format with metadata fields (priority, status, area, etc.) followed by a details section.

## Installation

No installation needed — the tool is already available as an OpenClaw skill. Simply run it with Python:

## Global Options

- `--file <path>`: Path to IDEAS.md file (default: auto-detects workspace root IDEAS.md)

```bash
python3 scripts/idea_manager.py <command> [options]
```

## Usage

### List All Ideas
```bash
python3 scripts/idea_manager.py read
```

### Find a Specific Idea
```bash
python3 scripts/idea_manager.py read --id IDEA-001
```

### Search Ideas
```bash
python3 scripts/idea_manager.py read --search "cron"
```
Searches for the keyword in titles and details (case-insensitive).

### Add a New Idea (CLI)

#### Using Explicit ID
```bash
python3 scripts/idea_manager.py write \
  --id IDEA-001 \
  --title "Add cron failure alerts" \
  --priority high \
  --status active \
  --area cron,monitoring \
  --source "User request" \
  --details "Configure failureAlert..."
```
Required: `--id`, `--title`  
Recommended: `--priority`, `--status`, `--area`, `--details`

#### Using Auto-Generated ID
If you don't want to manually track ID numbers, use `--auto-id` to have the script calculate the next available `IDEA-NNN` sequence:
```bash
python3 scripts/idea_manager.py write \
  --auto-id \
  --title "Add cron failure alerts" \
  --priority high \
  --status active \
  --details "Configure failureAlert..."
```

### Add a New Idea (JSON - Recommended for Scripts)
```bash
python3 scripts/idea_manager.py write --json '{
  "id": "IDEA-001",
  "title": "Add cron failure alerts",
  "priority": "high",
  "status": "active",
  "area": "cron,monitoring",
  "source": "User request",
  "details": "Configure failureAlert..."
}'
```
Note: JSON must include both `id` and `title` fields.
Or from a file:
```bash
python3 scripts/idea_manager.py write --json @path/to/idea.json
```

### Update an Existing Idea
```bash
python3 scripts/idea_manager.py edit --id IDEA-001 --status completed
```

### Delete an Idea
```bash
python3 scripts/idea_manager.py delete --id IDEA-001 --decision "Replaced by LRN-20260822-001"
```

Removes the entry from `IDEAS.md` permanently. The `--decision` flag records why it was removed (recommended). The content is recoverable from git history.

### Archive Completed Items
```bash
python3 scripts/idea_manager.py archive
python3 scripts/idea_manager.py archive  # archives completed items only; --status is restricted to 'completed'
```

Moves matching entries to `memory/IDEAS-Archive-YYYY-MM-DD.md`, removes them from `IDEAS.md`, and reindexes the remaining entries sequentially (IDEA-001, IDEA-002, …). The `--decision` field is included in the archive record when present. Any `related_files` references are updated automatically.

### See Summary Statistics
```bash
python3 scripts/idea_manager.py status
```

Shows total count and distribution by status, priority, and area.

For programmatic use, add `--json`:
```bash
python3 scripts/idea_manager.py status --json
```
Returns JSON like `{"total": 29, "by_status": {...}, "by_priority": {...}, "by_area": {...}}`

### Export All Ideas as JSON
```bash
python3 scripts/idea_manager.py read --json
```

Useful for scripting or processing with tools like `jq`.

### Generate a Report (Markdown Table)
```bash
python3 scripts/idea_manager.py report
```

Generates a markdown table of all non-completed items (status != completed), ready for pasting into chat or docs. Use `--json` for structured output:
```bash
python3 scripts/idea_manager.py report --json
```

Filter by a specific status (including `completed`):
```bash
python3 scripts/idea_manager.py report --status pending
```

Sort the results (default: oldest first):
```bash
python3 scripts/idea_manager.py report --sort id-asc   # Oldest first (default)
python3 scripts/idea_manager.py report --sort id-desc   # Newest first
python3 scripts/idea_manager.py report --sort status    # Group by status
```

## Available Fields

| Field | Description | Example |
|-------|-------------|---------|
| `id` | Unique identifier | `IDEA-001`, `BUG-003` |
| `title` | Short description | "Add cron failure alerts" |
| `logged` | When logged (ISO format) | `2026-08-10T12:30:00Z` |
| `priority` | Importance | `low`, `medium`, `high`, `critical` |
| `status` | Current state | `active`, `pending`, `completed`, `superseded`, `blocked` |
| `area` | Domain(s) affected | `cron`, `monitoring`, `docs` |
| `source` | Where it came from | `User request`, `Bug report` |
| `recurrence_count` | Times pattern repeated | `3` |
| `first_seen` / `last_seen` | Date range | `2026-08-01` |
| `related_files` | Files touched | `TOOLS.md`, `AGENTS.md` |
| `pattern_key` | For recurring patterns | `cron.failure-alert` |
| `tags` | Free-form tags | `urgent,backend` |
| `decision` | Final outcome | "Replaced by LRN-20260810-002" |
| `owner` | Responsible person | `Ken` |
| `details` | Full description | Multi-line explanation |

## Status Meanings

- **`active`**: Currently being worked on or relevant
- **`pending`**: Waiting on something external
- **`blocked`**: Cannot proceed due to dependency
- **`completed`**: Resolved or implemented
- **`superseded`**: Replaced by a better approach

## Tips

- Use **JSON input** (`--json`) when calling from scripts or other tools — it's more reliable than long CLI flag lists.
- Use `idea-manager delete` to remove ideas cleanly — no need to manually edit `IDEAS.md`.
- Use `idea-manager archive` to prune completed items and reindex the list, keeping `IDEAS.md` tidy.
- Use **`--search`** to quickly find ideas by keyword in titles or details.
- Combine filters like `--search`, `--status`, and `--area` to narrow results.
- The tool validates entries and prevents duplicate IDs automatically.
- All writes are atomic — if the process is interrupted, the file won't be corrupted.
- Use `--json` output with `jq` to query and filter ideas programmatically.
