---
name: "deck-date-sync"
description: "Sync Deck card dates with GitHub. Use when \"check/sync/update dates in Deck\", \"check last updated dates\", \"make sure dates current\", \"Project dates Deck\"."
metadata: {"openclaw":{"emoji":"🔄","requires":{"bins":["gh","node","pass"],"env":["NEXTCLOUD_URL","NEXTCLOUD_USER","NEXTCLOUD_TOKEN"],"always":true},"primaryEnv":"NEXTCLOUD_TOKEN"}}
---

# Deck Date Sync

Compare GitHub repo `updated_at` dates with "Last updated" text in Nextcloud Deck Project cards. Update Deck when GitHub is newer.

## Quick Reference

| User says | Do this |
|-----------|---------|
| "Check dates in Deck" | Full sync: query GitHub, query Deck, compare, update mismatches |
| "Sync dates between GitHub and Deck" | Full sync |
| "Update dates in Nextcloud Deck" | Full sync (GitHub is source of truth) |
| "Check last updated dates on Deck" | Full sync |
| "Make sure dates are current" | Full sync |
| "Check Project dates on Deck" | Full sync |
| "Check last updated dates make sure they're current" | Full sync |

## Important Rules

1. **GitHub is the source of truth.** The Deck "Last updated" date must match the GitHub `updated_at` timestamp. If GitHub is newer, update Deck. If Deck is newer or equal, leave it alone.

2. **"Last updated" means CODE commits only.** Tooling, plumbing, CI config, documentation, agent workflow changes — these are NOT "Last updated" dates. Only actual code changes to the project count. Do not update the Deck date for non-code work.

3. **Always read this skill and the openclaw-nextcloud skill before acting.** Do not assume you remember the procedure or the gotchas. Cold starts happen — read the skill files first.

4. **Confirm before updating.** Show the comparison table to the user and ask for confirmation before making any Deck edits. Never silently update cards.

5. **Stop and ask if confused.** If a card doesn't map to a repo, if a PAT is missing, if a date format is ambiguous — stop and ask. Don't improvise or make assumptions about which card maps to which repo.

## Workflow

### Step 1: Read skills

Read this SKILL.md and the openclaw-nextcloud skill (`~/.openclaw/workspace/skills/@keithvassallomt/openclaw-nextcloud/SKILL.md`) before starting. Do not skip this step.

### Step 2: Determine which repos to check

Ask the user which repos they want to sync, or check all repos if they don't specify.

**Account structure:**

| Account | Type | PAT entry | Repo count |
|---------|------|-----------|------------|
| kendawson-online | Personal | `github-pat-kendawson-online` (read-only) | 12 |
| freetv-today | Org | `github-pat-freetv-today` (read-only) | varies |
| edumatic3k | Org | `github-pat-edumatic3k` (read-only) | varies |
| swatchtime | Org | `github-pat-swatchtime` (read-only) | varies |
| solacenetwork | Org | `github-pat-solacenetwork` (read-only) | varies |

All PATs are read-only — you can query dates but cannot push/commit.

To see all available PATs: `pass ls`

### Step 3: Query GitHub updated_at dates

For each repo, use `gh api`:

```bash
pass show github-pat-kendawson-online > /tmp/ghtoken.txt 2>/dev/null
TOKEN=$(cat /tmp/ghtoken.txt | tr -d '\n')
rm -f /tmp/ghtoken.txt
export GH_TOKEN="$TOKEN"

gh api repos/kendawson-online/<repo> --jq '.updated_at'
```

For org repos, use the corresponding org PAT:

```bash
pass show github-pat-<org-slug> > /tmp/ghtoken.txt 2>/dev/null
TOKEN=$(cat /tmp/ghtoken.txt | tr -d '\n')
rm -f /tmp/ghtoken.txt
export GH_TOKEN="$TOKEN"

gh api repos/<org-slug>/<repo> --jq '.updated_at'
```

**Org slugs differ from display names:**
- `edumatic3k` (not "em3k")
- `solacenetwork` (not "SOLACE-Network")

Verify slugs via `GET /user/orgs` if unsure.

### Step 4: Query Nextcloud Deck Project cards

Set env vars from pass:

```bash
export NEXTCLOUD_URL="$(pass show nextcloud-url | tr -d '\n')"
export NEXTCLOUD_USER="$(pass show nextcloud-user | tr -d '\n')"
export NEXTCLOUD_TOKEN="$(pass show nextcloud-token | tr -d '\n')"
```

List all cards on the Projects board (id 3):

```bash
cd ~/.openclaw/workspace/skills/@keithvassallomt/openclaw-nextcloud
node scripts/nextcloud.js cards list --board 3
```

**Always use `cards list` — NOT `boards get`.** `boards get` returns false-empty stacks. See TOOLS.md for Deck gotchas.

### Step 5: Compare dates

For each card that maps to a GitHub repo:
- Extract the "Last updated" date from the card's `description` field
- Compare with the GitHub `updated_at` date
- Build a comparison table showing: Project, GitHub date, Deck date, Match status

**Card-to-repo mapping is not always 1:1.** Some variations exist:
- Card title "Vanilla Timeline (vantl)" → repo `vantl`
- Cube UI" → repo `3d-cube-ui`
- Card title "To Do List" → repo `todo`
- Org cards may reference multiple repos (e.g., FreeTV Today → freetv-server + freetv-viewer)

If a card's "Last updated" text contains parenthetical annotations (e.g., "(Agent established canonical fork+PR workflow; board now used for code-work tracking)"), strip those — they're tooling/plumbing metadata, not code dates.

### Step 6: Present comparison and confirm

Show the user the comparison table:

```
Project        GitHub date      Deck date        Status
vantl          2026-07-26       2026-02-21       stale
3D Cube UI     2026-07-23       2026-07-21       stale
todo           2026-07-18       2026-07-18       match
```

Ask: "Want me to update the stale cards?"

Do NOT proceed with updates until the user confirms.

### Step 7: Update Deck cards

For each mismatch where GitHub is newer:

1. Get the full card description
2. Swap the "Last updated" line with the GitHub date (no parenthetical annotations)
3. Write the updated description to a temp file (e.g. `/tmp/nc/desc.md`)
4. Run `format /tmp/nc/desc.md` to escape shell-quoting gotchas
5. Use the CLI tool to update:

```bash
cd ~/.openclaw/workspace/skills/@keithvassallomt/openclaw-nextcloud
node scripts/nextcloud.js cards edit --board 3 --stack <stackId> --card <cardId> --description "$(format /tmp/nc/desc.md)"
```

**Gotchas for card edits:**

| Gotcha | Fix |
|--------|-----|
| `cards edit` REQUIRES `--stack <id>` even for description-only changes | Get stackId from `cards list --board 3` first |
| Never inline multi-line descriptions in exec (shell quoting breaks) | Write to temp file, then pass via the `format` tool: `--description "$(format /tmp/desc.md)"`. Double quotes required. See `docs/format-tool.md` for details |
| Direct API PUT fails with 401 CORS/auth | Always use CLI tool, never direct Python/shell API calls |
| No `scripts/nextcloud-env.sh` convenience script | Set env vars from `pass` manually each time |
| `boards get` returns false-empty stacks | Use `cards list --board <id>` instead |

### Step 8: Verify and report

After updates, re-read the updated cards to confirm the dates match. Report the final comparison table.

## Notes

- This skill only updates the "Last updated" text in card descriptions — it does not move cards between stacks, change titles, or modify any other card fields.
- The Projects board (id 3) is an index board. Per-project boards have their own separate tracking.
- If an org card references multiple repos, the "Last updated" date should reflect the most recently updated repo in that org.