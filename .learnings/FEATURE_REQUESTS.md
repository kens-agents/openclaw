# Feature Requests

Capabilities requested by the user.

---

## [FEAT-20260729-001] Charts and Progress visualization

**Logged**: 2026-07-29T02:45:00Z
**Priority**: medium
**Status**: pending
**Area**: frontend

### Requested Capability
Implement actual charting on the `/charts` and `/progress` placeholder pages.

### User Context
The current `/charts` and `/progress` routes render placeholder text and back buttons. The user wants real visualizations for weight over time and pushup progress.

### Complexity Estimate
medium

### Suggested Implementation
- Use a lightweight charting library (e.g., Chart.js) compatible with Preact.
- `/charts`: render weight history line chart.
- `/progress`: render daily pushup bar/line chart.
- Read history from localStorage/userData and filter relevant entries.

### Metadata
- Frequency: first_time
- Related Features: Dashboard recent activity, Stats page
- Pattern-Key: frontend.charting

---

## [FEAT-20260729-002] Reminder interval / pushup reminders

**Logged**: 2026-07-29T02:45:00Z
**Priority**: low
**Status**: pending
**Area**: frontend

### Requested Capability
Enable the reminder interval selector in Settings and actually remind the user to do pushups.

### User Context
The reminder interval select in Settings is currently disabled because the reminder system is not implemented. The UI copy says "coming soon."

### Complexity Estimate
medium

### Suggested Implementation
- Use browser notifications or background sync for reminders.
- Persist reminder interval in userData.
- Respect Do Not Disturb / permission states.

### Metadata
- Frequency: first_time
- Related Features: Settings page, daily goal
- Pattern-Key: frontend.reminders

---

## [FEAT-20260729-003] Memory-system: Pattern-Key deduplication

**Logged**: 2026-07-29T23:50:00Z
**Priority**: medium
**Status**: pending
**Area**: memory, self-improvement

### Requested Capability
Add Pattern-Key-based deduplication to the memory scripts so recurring learnings are linked or updated rather than duplicated.

### User Context
The self-improving-agent skill recommends grepping by `Pattern-Key` first, bumping `Recurrence-Count`, and linking with `**See Also**` when a similar entry already exists. The current memory scripts do not enforce this; they are mostly manual.

### Complexity Estimate
medium

### Suggested Implementation
- In `promote_to_memory.py` and `archive_cleanups.py`, parse the `Pattern-Key` metadata field.
- Before adding a new `.learnings/` entry, check for an existing entry with the same `Pattern-Key`.
- If found: bump `Recurrence-Count`, update `Last-Seen`, and add a `**See Also**` link instead of creating a duplicate.
- If no match: create the entry with `Recurrence-Count: 1` and `First-Seen` / `Last-Seen` timestamps.

### Metadata
- Frequency: first_time
- Related Features: `promote_to_memory.py`, `archive_cleanups.py`, `.learnings/LEARNINGS.md`, `.learnings/ERRORS.md`
- Pattern-Key: memory.pattern-key-dedup

---

## [FEAT-20260729-004] Memory-system: Session-end error detection review

**Logged**: 2026-07-29T23:50:00Z
**Priority**: low
**Status**: pending
**Area**: memory, self-improvement, hooks

### Requested Capability
Review and possibly extend the self-improvement hook's session-end error detection to better triage and route errors into `.learnings/ERRORS.md`.

### User Context
The existing hook (`~/.openclaw/hooks/self-improvement/`) already sweeps ended sessions for error patterns and appends redacted excerpts to `.learnings/ERRORS.md`. It is unclear whether the current pattern list and triage flow are always useful, or whether false positives are being logged.

### Complexity Estimate
low

### Suggested Implementation
- Inspect the hook's `handler.js`/`handler.ts` error-pattern list and triage logic.
- Add a small `docs/self-improvement-hook.md` documenting what the hook catches and how to triage it.
- Optionally add a flag or filter to suppress known-noisy patterns.
- Consider wiring a cron or heartbeat to surface stale untriaged errors.

### Metadata
- Frequency: first_time
- Related Features: `~/.openclaw/hooks/self-improvement/`, `.learnings/ERRORS.md`, `promote_to_memory.py`
- Pattern-Key: memory.session-end-error-detection
