# Learnings

Corrections, insights, and knowledge gaps captured during development.

**Categories**: correction | insight | knowledge_gap | best_practice

---

## [LRN-20260716-001] best_practice

**Logged**: 2026-07-16T17:34:00-04:00
**Priority**: critical
**Status**: promoted
**Area**: config

### Summary
When an email send reports an error, do NOT blindly retry — it may have already succeeded. Cap retries and report to the user.

### Details
Himalaya's `template send` performs SMTP send FIRST, then attempts to APPEND the message to the Sent folder via IMAP. If the Sent-folder alias is wrong (e.g. `Sent` vs Hostinger's `INBOX.Sent`), the IMAP APPEND fails and Himalaya returns an error — but the email was already delivered. Repeated "error" retries each deliver a duplicate. We sent 4 duplicate "Re: test" replies to ken@ this way on 2026-07-16.

### Suggested Action
Hard rule: **MAX 3 send attempts per email, then STOP and report to the user.** Treat a failed-looking send as potentially-already-sent. Promoted to MEMORY.md (Email section) and TOOLS.md (Email section).

### Metadata
- Source: user_feedback + error
- Related Files: ~/bin/himalaya/config.toml, .learnings/ERRORS.md#ERR-20260716-001
- Tags: email, himalaya, retry-cap, duplicate-prevention
- See Also: ERR-20260716-001
- Pattern-Key: email.smtp-sends-despite-imap-error
- Recurrence-Count: 1
- First-Seen: 2026-07-16
- Last-Seen: 2026-07-16
