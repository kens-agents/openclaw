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
