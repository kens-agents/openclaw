## [LRN-20260828-004] best_practice: thorough self-review before submitting PRs

**Logged**: 2026-08-28T08:04:00Z
**Priority**: high
**Status**: active
**Area**: skills, github, pr-workflow
**Pattern-Key': workflow.pr-self-review

### Summary
After submitting PR #19 to add metadata fields to openclaw-nextcloud tasks, the maintainer had to make 7 significant corrections in commit ad2b868 to fix fundamental flaws in our implementation. This was surprising and disappointing - our initial submission required substantial rework rather than being ready to merge. Going forward, we must implement more thorough self-review practices before submitting PRs upstream.

### The 7 Issues Fixed by Maintainer:
All issues stemmed from matching iCalendar properties against the whole VCALENDAR instead of the specific component (VTODO/VEVENT) they belong to:

1. **Component Scoping in Property Updates** 
   - `_updateProperty` matched against entire VCALENDAR
   - Caused `tasks edit --start` to rewrite VTIMEZONE DST rules (1970 dates) instead of task's DTSTART
   - Left task with no start time while reporting success
   - Also affected VALARM's SUMMARY and DESCRIPTION
   - Fix: Scoped property operations to VTODO/VEVENT's own lines only

2. **Null Value Handling for Property Clearing**
   - Setting properties to empty string (`""`) didn't clear them
   - `_updateProperty(..., null)` returned calendar unchanged
   - Old values were re-uploaded, CLI still reported success
   - Fix: `_updateProperty` now removes property when value is null; empty string flags remain errors

3. **Folded Line Handling**
   - Property value replacement only replaced first line
   - Left continuation lines behind to be appended to new value
   - Fix: Replacement now takes continuation lines with it

4. **Value Type Preservation (RFC 5545 Compliance)**
   - DTSTART/DUE didn't keep their RFC 5545 value type
   - DATE values should be written as `VALUE=DATE`, not DATE-TIME
   - Mixing DATE and DATE-TIME (e.g., DATE DUE with DATE-TIME DTSTART) breaks RFC 5545 §3.6.2
   - DATE-only `--due` was landing on previous day west of UTC
   - Fix: Preserve value types; reject mixing DATE/DATE-TIME with clear explanation

5. **URL Property Encoding**
   - URL values were escaped as TEXT type instead of URI type
   - Commas became `\,` and showed as literal backslashes in other clients
   - Fix: Write URL values literally with proper URI type; reject values that would break property lines upfront

6. **Incomplete UTC Time Handling**
   - Initial fix was incomplete - COMPLETED and DTSTAMP still used local time with Z suffix
   - Fix: Apply UTC helper consistently to all timestamp fields; retire shadowed local function definitions

7. **Missing Properties in Task List Output**
   - `tasks list` wasn't reading all fields from VTODO
   - Was getting start from 1970 DST rule instead of task's own DTSTART
   - Fix: Made `tasks list` read every field from the VTODO

### Testing Improvements:
- Added 11 regression tests covering the fixes
- Each test fails against the pre-fix bundle
- Total: 49/49 unit tests + 26/26 safety features pass

### Key Learnings for Future PR Submissions:
1. **Always scope property operations** to the specific component (VTODO/VEVENT) being modified
2. **Implement proper null handling** - distinguish between "unset to null" (clears property) vs "empty string" (error)
3. **Handle folded lines correctly** per RFC 7986 when replacing multi-line property values
4. **Preserve RFC 5545 value types** - respect DATE, DATE-TIME, URI, TEXT distinctions
5. **Use correct property encoding types** - don't escape URI values as TEXT
6. **Apply consistent UTC handling** across all timestamp fields
7. **Verify end-to-end functionality**: set → list → verify visible in output
8. **Test both setting AND retrieving** properties
9. **Run existing tests** to ensure no regressions
10. **Consider edge cases**: all-day tasks, mixed value types, folded lines, null values

### Moving Forward:
Before submitting any future PRs, we will:
1. Conduct thorough self-review using the checklist above
2. Run all existing tests to ensure no regressions
3. Add comprehensive test cases for new functionality
4. Verify end-to-end functionality with live Nextcloud instances
5. Review for RFC compliance where applicable
6. Only submit when confident the PR is ready to merge with minimal maintainer effort

### Related Learning:
- Builds on [LRN-20260828-002]: Thorough property handling in CalDAV implementations
- See also: [LRN-20260823-001]: Upstream development repo is source of truth

### Metadata
- Source: reflection
- Pattern-Key': workflow.pr-quality
- Recurrence-Count: 1
- First-Seen: 2026-08-28
- Last-Seen: 2026-08-28