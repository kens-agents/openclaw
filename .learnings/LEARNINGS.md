## [LRN-20260723-001] knowledge_gap

**Logged**: 2026-07-23T13:33:00Z
**Priority**: medium
**Status**: pending
**Area**: tools

### Summary
Confusion between Nextcloud Deck (project management) and Nextcloud Tasks (CalDAV-based to-do list)

### Details
The agent initially checked the wrong component when the user asked about 'Nextcloud Tasks' (checked Deck instead of Tasks). After clarification, the correct CalDAV-based tasks were retrieved.

### Suggested Action
When the user asks about 'Nextcloud Tasks', first confirm they mean the CalDAV tasks (not Deck project boards), then use the `tasks list` command instead of `boards list`.

### Metadata
- Source: user_correction
- Related Files: `openclaw-nextcloud` skill, `TOOLS.md`
- Pattern-Key: nextcloud.component-misidentification
- Recurrence-Count: 1
- First-Seen: 2026-07-23
- Last-Seen: 2026-07-23

---
