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

## [LRN-20260724-001] knowledge_gap

**Logged**: 2026-07-24T17:59:00Z
**Priority**: high
**Status**: pending
**Area**: config

### Summary
Weather queries should check MEMORY.md for user's location before using hardcoded defaults

### Details
When user asked "What is today's weather?", the agent used the `10day-forecast` skill's hardcoded location (Pleasant Garden, NC) instead of checking MEMORY.md for the user's actual stored location. The `10day-forecast` skill is specifically for "extended forecast" requests and is tied to Pleasant Garden, NC per its SKILL.md. However, for current weather queries, the agent should:
1. First run `memory_search "location"` or read MEMORY.md
2. Use the stored location if found
3. Only fall back to defaults or ask the user if no location is stored

User correction: "I think that my location was saved in MEMORY.md as 'Pleasant Garden, NC' so you just had to read the MEMORY.md file."

### Suggested Action
For any location-dependent request (weather, travel, etc.):
1. Always run `memory_search "location"` first
2. If found in MEMORY.md, use that location
3. If not found, ask user "Where is your location?"
4. Never assume or hardcode locations without checking memory first

### Metadata
- Source: user_correction
- Related Files: `MEMORY.md`, `weather` skill, `10day-forecast` skill
- Pattern-Key: memory.location-check-required
- Recurrence-Count: 1
- First-Seen: 2026-07-24
- Last-Seen: 2026-07-24

---

## [LRN-20260724-002] best_practice

**Logged**: 2026-07-24T18:00:00Z
**Priority**: low
**Status**: pending
**Area**: config

### Summary
Weather responses should omit source attribution and live-link metadata

### Details
User feedback: "In the future you can leave this part off: Source: wttr.in for Pleasant Garden, NC [Live update: https://wttr.in/Pleasant%20Garden?T]"

Weather responses should be clean and direct without:
- Source attribution lines (e.g., "Source: wttr.in")
- Live update links or URLs
- Metadata footers

Keep only the essential weather data (temperature, conditions, forecast breakdown).

### Suggested Action
Format weather responses as concise data only:
- Current conditions (temp, conditions, wind)
- Forecast breakdown (morning/noon/evening/night)
- No source links, no metadata, no "live update" URLs

### Metadata
- Source: user_feedback
- Related Files: N/A (formatting preference)
- Pattern-Key: weather.response-format
- Recurrence-Count: 1
- First-Seen: 2026-07-24
- Last-Seen: 2026-07-24

---

## [LRN-20260724-003] knowledge_gap

**Logged**: 2026-07-24T17:02:00Z
**Priority**: high
**Status**: resolved
**Area**: config

### Summary
Email account `nextcloud@kendawson.cloud` is hosted on Hostinger IMAP, not Nextcloud — account name is misleading

### Details
When checking email with himalaya, I incorrectly assumed the account was a Nextcloud mail account because of the email address `nextcloud@kendawson.cloud`. Ken clarified: "FYI this isn't nextcloud. This is a personal email account hosted on Hostinger.com. The name just happens to be 'nextcloud@kendawson.cloud' because you share this account with the Nextcloud server."

This is a standard Hostinger IMAP account (`imap.hostinger.com` / `smtp.hostinger.com`) that happens to be shared with the Nextcloud server for administrative purposes. The account name in himalaya config is `[nextcloud]` but it's not Nextcloud mail.

### Suggested Action
When working with the `nextcloud@kendawson.cloud` email account:
- Treat it as Hostinger IMAP, not Nextcloud mail
- Use standard IMAP commands (himalaya works fine)
- Remember Hostinger's namespace convention: all subfolders use `INBOX.` prefix
- Don't confuse the account name with the mail provider

### Metadata
- Source: user_correction
- Related Files: `~/.config/himalaya/config.toml`, `himalaya` skill, `TOOLS.md`
- Pattern-Key: email.provider-misidentification
- Recurrence-Count: 1
- First-Seen: 2026-07-24
- Last-Seen: 2026-07-24

---
