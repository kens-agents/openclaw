---
name: workspace-context-audit
version: 1.0.1
description: "Audit workspace context files against OpenClaw best practices. Compresses, offloads, and links injected files to keep token budgets lean. Use when Ken says \"review workspace files\", \"audit system files\", \"check system files\", \"review system files\", \"workspace audit\", \"context audit\", \"are our files too big\", or \"prune MEMORY.md\". Discusses workspace maintenance and token budget management."
metadata: {"clawdbot":{"emoji":"🔍","requires":{"bins":[],"env":[]}}}
---

# Workspace Context Audit

Audit workspace context files against official OpenClaw best practices. Compresses, offloads, and links injected files to keep token budgets lean. Ensures offloaded docs stay current.

## Quick Reference

| User wants... | Do this |
|---------------|---------|
| Routine monthly check | → Step 1–8: measure, review docs, audit files, offload, link, verify |
| Fix a file over budget | → Step 1: identify which file, then Step 4: audit that file specifically |
| Prune MEMORY.md growth | → Step 4 (MEMORY.md): review promoted entries, move how-tos to docs/ |
| Check if docs/ is stale | → Step 3: list docs/, compare against current workspace state |
| Update README.md | → Step 7: compare against actual skills/, docs/, services, cron jobs |

## Core Principles

1. **Follow official OpenClaw best practices.** The official docs at docs.openclaw.ai are authoritative for how each file should be structured, sized, and formatted. Re-read the relevant pages each audit — they may have changed since the last run.
2. **Check existing docs/ before creating new ones.** The `workspace/docs/` folder already has offloaded content. Often an audit just means updating an existing doc, not creating a new one. Don't duplicate — extend. Only create a new doc when nothing relevant exists.

## When to run

| Trigger | Threshold |
|---------|-----------|
| Monthly routine | Calendar reminder |
| MEMORY.md bloated | Exceeds ~3,000 chars |
| USER.md near cap | Exceeds ~3,200 chars (80% of 4,000 hard cap) |
| After workspace changes | New skills, docs, services added |
| After automated promotion | `promote_scan.py` / `promote_to_memory.py` have been running |

## Budgets

| File | Hard cap | Practical target |
|------|----------|-----------------|
| USER.md | 4,000 chars | ≤ 2,500 chars |
| MEMORY.md | 20,000 chars | ≤ 3,500 chars |
| AGENTS.md | 20,000 chars | ≤ 10,000 chars |
| TOOLS.md | 20,000 chars | ≤ 7,000 chars |
| SOUL.md | 20,000 chars | ≤ 2,500 chars |
| BOOT.md | 20,000 chars | ≤ 2,500 chars |
| HEARTBEAT.md | 20,000 chars | ≤ 2,000 chars |
| IDENTITY.md | 20,000 chars | ≤ 1,500 chars |
| **Total injected** | **60,000 chars** | **≤ 30,000 chars** |

## Procedure

### Step 1: Measure current sizes

Run `wc -c` on all workspace root files. Compare against budgets above. Note any files that are over practical targets or near hard caps.

### Step 2: Review official OpenClaw best practices

Fetch and review the relevant official docs. Key pages:

| Page | URL | What to check |
|------|-----|---------------|
| Agent workspace | `docs.openclaw.ai/concepts/agent-workspace` | File structure, backup strategy |
| SOUL.md | `docs.openclaw.ai/concepts/soul` | Behavioral, not encyclopedic |
| User model | `docs.openclaw.ai/concepts/user-model` | Directive format, observed dates |
| Memory | `docs.openclaw.ai/concepts/memory` | What goes where, file budgets |
| Heartbeat | `docs.openclaw.ai/gateway/heartbeat` | Periodic turns, not background tasks |
| AGENTS.md default | `docs.openclaw.ai/reference/AGENTS.default` | Default templates |

Note any new guidance that wasn't in the last audit.

### Step 3: Review existing offloaded docs

List all files in `docs/`. Check for:

| Problem | What to look for |
|---------|-------------------|
| Stale content | References to deprecated tools, old paths, outdated configs |
| Missing docs | Content recently offloaded but no doc file yet |
| Gaps | New services, tools, or procedures not documented |

### Step 4: Audit each workspace file

Review each file for content that should be:

| Action | When to apply | Example |
|--------|--------------|---------|
| **Offload to `docs/`** | Detailed procedures the agent only needs when actively working on that topic | Full credential table → `docs/credentials.md` |
| **Compress** | Verbose sections that could be expressed more concisely | Repeated patterns → one-line rule |
| **Remove** | Stale entries, superseded rules, duplicate information | Old mailbox info no longer relevant |
| **Restructure** | USER.md entries missing observed dates, MEMORY.md entries that are diary-style | Flat list → `<!-- observed: ... | status: active -->` directive |

**Priority order** (biggest token impact first):

| Priority | File | Why |
|----------|------|-----|
| 1 | USER.md | Smallest hard cap (4,000), most likely to overflow |
| 2 | TOOLS.md | Grows with every new tool/gotcha |
| 3 | AGENTS.md | Grows with every new procedure |
| 4 | MEMORY.md | Automated scripts can bloat it over time |
| 5 | SOUL.md, BOOT.md, HEARTBEAT.md, IDENTITY.md | Usually stable |

### Step 5: Create or update offloaded documents

For content being offloaded:
1. Create a new `docs/<topic>.md` file or update an existing one
2. Move the detailed content there, keeping a one-line pointer in the main file
3. Use the pattern: `See \`docs/<topic>.md\` for full details.`

### Step 6: Replace inlined content with links

In each main file, replace detailed sections with:
- A one-line summary of what the section covers
- A link to the offloaded doc: `See \`docs/<topic>.md\` for ...`

The link pattern is the contract — the agent reads the main file, and follows links when it needs detail.

### Step 7: Update README.md

The operations manual (`README.md`) is human-facing, not injected. Review it for:

| Check | What to compare |
|-------|-----------------|
| Stale skills list | Compare against actual `skills/` directory |
| Stale docs list | Compare against actual `docs/` directory |
| Missing services | New channels, APIs, integrations |
| Outdated cron jobs | Compare against `cron list` output |
| Missing sections | New procedures or conventions not yet documented |

### Step 8: Verify total injected size

Run `wc -c` again on all workspace root files. Confirm total injected size is within the 60,000-char budget and ideally under 30,000 chars.

## When Nothing Can Be Compressed

If a file is over budget but nothing can be offloaded or compressed further:
1. Move detailed historical entries to `memory/YYYY-MM-DD.md` daily notes
2. Move how-tos to `TOOLS.md` or `docs/` (even if they seem borderline)
3. Merge similar rules into compound directives (e.g. "Always X and Y" instead of two separate rules)
4. Raise the bootstrap budget in `openclaw.json` as a last resort (costs more tokens per session)

## USER.md directive format

Per official docs, USER.md entries should use this format:

```md
<!-- observed: YYYY-MM-DD | status: active -->
- Always/Never/Prefer <behavioral instruction>.
```

When a preference changes, supersede in place:

```md
<!-- observed: 2026-05-10 | status: superseded -->
- Prefer detailed explanations for every code change.

<!-- observed: 2026-07-27 | status: active -->
- Prefer concise implementation summaries unless more detail is requested.
```

## MEMORY.md pruning rules

| Action | When to apply |
|--------|--------------|
| **Keep** | Standing rules, verified facts, boundary conditions, red lines |
| **Move to `docs/` or `TOOLS.md`** | How-tos, configuration details, tool-specific gotchas |
| **Move to daily notes** | Time-bound observations, one-off events |
| **Remove entirely** | Superseded rules, duplicate entries, diary-style observations |
| **Review critically** | Entries added by `promote_scan.py` / `promote_to_memory.py` — may be too specific or time-bound |

## Output

After completing the audit, report:

1. Which files were changed and by how much (before/after sizes)
2. Which new docs were created or updated
3. Which links were added
4. Any files still over budget or near hard caps
5. Any new official guidance that should be incorporated
