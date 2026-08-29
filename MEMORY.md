# MEMORY.md — Long-Term Rules
Durable facts & standing rules (not a diary). See `TOOLS.md`, `AGENTS.md`, `USER.md`.

## Primary Task — Ken's Active Topic Takes Priority
When Ken is actively discussing or working on a topic with the agent, that topic is the **Primary task**. Heartbeat, error-triage, cron jobs, and background maintenance tasks are deferred until the current conversation with Ken has reached a natural conclusion. Do not interrupt an active discussion with autonomous checks.

## Self-Improvement Hook — ACTIVE
Installed at `~/.openclaw/hooks/self-improvement/` and wired in `openclaw.json` (fires on bootstrap/reset). Active; verify hook dir + config.

## Memory Search
Local embedding model (no API key). Update with `openclaw memory status --index --agent main`. See `docs/memory/memory-search.md`.

## Gateway Runtime — Never Restart
Only humans can stop/restart gateway. When gateway stops, so do you. Agent can edit config but Ken validates/restarts (see AGENTS.md Red Lines)

## Status Check Preference
When Ken asks for status checks (cron, memory, weather, etc.), always provide current/live data instead of citing historical figures from memory or old sessions.

## Hostinger Boundaries
- No SSH/file copy without Ken's permission.
- Only access the site's working directory.
- Local (`~/Agents/`): dev/test; Hostinger: prod only — ask first.
- Cloudflare + Hostinger: read only; change when approved.
- On Hostinger: use PHP 8.4 CLI for Composer/Artisan.
- For Laravel + SPA: route unmatched GETs to SPA index.html.

## Deck Date Sync
Use `deck-date-sync` skill to update Deck dates (confirm GitHub is source of truth).

## Skill Development & ClawHub
Publishing rules live in AGENTS.md → ClawHub. Short version: explicit approval required, never publish untested, always `--dry-run` first.

## Documentation Search Precedence
- General docs: `clawddocs` skill and `search-openclaw` skill.
- Cloudflare queries only: Cloudflare MCP server.
- Else: OpenClaw documentation: https://docs.openclaw.ai


## What Belongs in MEMORY.md
MEMORY.md should contain only durable facts and standing rules—not time-bound observations or daily activity.

- **Keep**: Standing rules, verified facts, boundary conditions, red lines
- **Move to `docs/` or `TOOLS.md`**: How-tos, configuration details, tool-specific gotchas
- **Move to daily notes**: Time-bound observations, one-off events
- **Remove entirely**: Superseded rules, duplicate entries, diary-style observations

Daily observations belong in `memory/YYYY-MM-DD.md` and are accessible via memory search when needed.

## Promoted From Short-Term Memory (2026-08-29)

<!-- openclaw-memory-promotion:memory:memory/2026-08-22.md:5:8 -->
- idea-manager: implemented --delete and --archive, fixed paths, synced repos: Implemented `--delete` command in idea-manager with `--decision` flag to persist deletion reason to daily memory file.; Implemented `--archive` command to move completed entries to `memory/IDEAS-Archive-YYYY-MM-DD.md`, reindex remaining entries sequentially, and update `related_files` references.; Fixed path bug: both `memory_dir` and `archive_dir` now use `self.ideas_path.parent / 'memory'` (resolves to `~/workspace/memory/`), not `parent.parent`.; Added `--file` flag to idea-manager for flexible IDEAS.md path; auto-creates IDEAS.md template if missing. [score=0.825 recalls=0 avg=0.620 source=memory/2026-08-22.md:5-8]
<!-- openclaw-memory-promotion:memory:memory/2026-08-22.md:9:12 -->
- idea-manager: implemented --delete and --archive, fixed paths, synced repos: Made IDEAS.md user data: added to `.gitignore`, auto-created on first run, not tracked in git.; Restricted `--status` in `archive` to only accept `'completed'`; other values rejected with error.; Updated SKILL.md and README.md to document new behavior and flags.; Synced `~/Agents/idea-manager/` and `skills/idea-manager/` repos; pushed to GitHub. [score=0.825 recalls=0 avg=0.620 source=memory/2026-08-22.md:9-12]
<!-- openclaw-memory-promotion:memory:memory/2026-08-23.md:13:13 -->
- idea-manager: doc/code sync complete: **Note:** Initially confused the workspace git repo (tracks `skills/idea-manager/`) with the upstream `~/Agents/idea-manager/` repo. Clarified: upstream repo is canonical for GitHub; workspace repo is for local runtime snapshots. [score=0.812 recalls=0 avg=0.620 source=memory/2026-08-23.md:13-13]
<!-- openclaw-memory-promotion:memory:memory/2026-08-23.md:17:17 -->
- Self-correction: At ~09:26, I incorrectly introduced a "symlink vs copy" false dichotomy when Ken only asked for confirmation that ~/Agents/ is the GitHub source. Ken clarified files must be copied, not symlinked. Logged in `.learnings/` as LRN-20260823-002. [score=0.812 recalls=0 avg=0.620 source=memory/2026-08-23.md:17-17]
<!-- openclaw-memory-promotion:memory:memory/2026-08-23.md:23:26 -->
- idea-manager: published to ClawHub v1.0.0: **Preparation**: Reviewed skill structure, confirmed version `1.0.0` everywhere, removed stale `assets/` directory, added `.gitignore`.; **Topics set**: `ideas,idea-manager,idea-tracker,tools,productivity` (based on prior learning that `--topics` drives ClawHub categorization, not `--categories`).; **Dry run**: `clawhub publish /home/ken/Agents/idea-manager --version 1.0.0 --slug idea-manager --name "Idea Manager" --topics "ideas,idea-manager,idea-tracker,tools,productivity" --dry-run --json` returned `status: "would-publish"`, `fileCount: 3`.; **Actual publish**: Ran exactly once (per... [score=0.812 recalls=0 avg=0.620 source=memory/2026-08-23.md:23-26]
<!-- openclaw-memory-promotion:memory:memory/2026-08-23.md:29:32 -->
- idea-manager: published to ClawHub v1.0.0: "ok": true, "status": "published", "slug": "idea-manager", "displayName": "Idea Manager", [score=0.812 recalls=0 avg=0.620 source=memory/2026-08-23.md:29-32]
<!-- openclaw-memory-promotion:memory:memory/2026-08-23.md:5:8 -->
- idea-manager: doc/code sync complete: **Upstream repo:** `~/Agents/idea-manager/` is the source of truth for `github.com/kens-agents/idea-manager`.; **Installed copy:** `~/.openclaw/workspace/skills/idea-manager/` is a runtime working copy — changes **copied**, never **symlinked** (future ClawHub publish→install flow requires independent copies).; **Fixes made:**; Synced `scripts/idea_manager.py` to match the feature-complete root `idea_manager.py` (added: `--file`, `--search`, `--auto-id`, `--json` on write/status, `delete`/`archive` commands, backup-on-write, `_create_default_file()`). [score=0.812 recalls=0 avg=0.620 source=memory/2026-08-23.md:5-8]
<!-- openclaw-memory-promotion:memory:memory/2026-08-23.md:9:12 -->
- idea-manager: doc/code sync complete: Removed stale, empty `references/` directory (was referenced in SKILL.md).; Updated `README.md` to document the `--file` flag (Global Options section).; Updated `SKILL.md` to remove the dead `references/` pointer.; **Commit pushed:** `410e260` feat: synchronize idea-manager script and docs → `https://github.com/kens-agents/idea-manager.git` [score=0.812 recalls=0 avg=0.620 source=memory/2026-08-23.md:9-12]
