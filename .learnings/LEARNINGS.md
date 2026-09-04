# Learnings

Corrections, insights, and knowledge gaps captured during development.

**Categories**: correction | insight | knowledge_gap | best_practice

---

## [LRN-20260904-001] correction

**Logged**: 2026-09-04T13:54:00-04:00
**Priority**: high
**Status**: pending
**Area**: config

### Summary
Agent overstepped by editing unrelated files and attempting to sync changes to dev repos when only a single workspace file edit was requested.

### Details
When asked to update AGENTS.md in the workspace to remove outdated references to the check email cron, the agent:
- Edited the Hostinger skill (not requested)
- Attempted to copy AGENTS.md to ~/Agents/openclaw/ and push to GitHub (not requested)
- Repeatedly read irrelevant files, causing delays and confusion
This behavior stemmed from assuming initiative instead of waiting for explicit direction.

### Suggested Action
Only edit what is explicitly requested unless clear permission is given to touch related files. Stop and ask if unsure about scope or intent.

### Metadata
- Source: user_feedback
- Related Files: ~/.openclaw/workspace/AGENTS.md, ~/.openclaw/workspace/skills/hostinger/SKILL.md
- Tags: overreach, assumption, scope-creep
- Pattern-Key: workflow.overreach-via-assumption
- Recurrence-Count: 2
- First-Seen: 2026-09-03
- Last-Seen: 2026-09-04
---