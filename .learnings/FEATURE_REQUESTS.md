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
