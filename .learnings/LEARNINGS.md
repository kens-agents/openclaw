## [LRN-20260721-002] best_practice

**Logged**: 2026-07-21T22:33:00-04:00
**Priority**: medium
**Status**: pending
**Area**: config

### Summary
Don't narrate cache age or fetch process in chat — just output the result.

### Details
When fetching data from skills (e.g., weather forecast), Ken only wants the final result, not a narrative of the behind-the-scenes steps taken to get it. This is internal reasoning that should stay in chat unless he explicitly asks to see it. The user considers narration noise.

### Suggested Action
For skill outputs: perform the work internally, then present only the result. Do NOT say things like "The cron hasn't run yet because...", "I can see the cache is from...", "Let me check what's installed..." etc. Only surface process details when asked.

### Metadata
- Source: user_feedback (correction)
- Related Files: SKILL.md, AGENTS.md
- Tags: communication, transparency, output-quality
- Pattern-Key: ui.narrate-process
- Recurrence-Count: 1
- First-Seen: 2026-07-21
- Last-Seen: 2026-07-21

---

## [LRN-20260721-001] correction

**Logged**: 2026-07-21T08:51:00-04:00
**Priority**: high
**Status**: promoted
**Area**: config

### Summary
Do NOT check mail proactively during heartbeats, even if AGENTS.md suggests it. Mail checks are "Ask first" external actions and must be done on request only.

### Details
The agent checked unread mail during a heartbeat, citing the "Things to check" list in AGENTS.md. Ken corrected this, stating that mail checks should be done on request only. The "emails for urgent unread messages" line was subsequently removed from AGENTS.md to prevent this recurrence.

### Suggested Action
Treat all email operations (list, read, search) as "Ask first" actions. Do not include them in proactive heartbeat routines.

### Metadata
- Source: user_feedback (correction)
- Related Files: AGENTS.md
- Tags: email, heartbeat, proactive, boundaries
- Pattern-Key: email.no-proactive-checks
- Recurrence-Count: 1
- First-Seen: 2026-07-21
- Last-Seen: 2026-07-21

---
