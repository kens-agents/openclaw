# 10-Day Forecast Skill — Mini Spec

**Date:** 2026-08-23  
**Status:** Draft  
**Goal:** Transform the current location-specific weather fetch into a generic, publishable ClawHub skill.

---

## 1. Overview

The `10day-forecast` skill currently hard-codes location and units. This spec outlines the work to make it generic, configurable, and ready for ClawHub publishing.

**V1 Scope:** USA only (international i18n deferred).

---

## 2. Architecture

### Three-script model (separation of concerns)

| Script | Responsibility | Status |
|--------|----------------|--------|
| `fetch.py` | Fetches weather data from Weather Underground, writes raw JSON to `10-day-weather.json` | **Unchanged** — leave as-is |
| `output.py` | Reads JSON, applies emoji mapping, formats to markdown, outputs forecast string | **New** |
| `log_conditions.py` | Temporary: reads JSON, logs conditions/emoji to `condition-log.jsonl` for 2-week data gathering | **New (temporary)** |

### Why three scripts?

- No mega-script that mixes fetching, formatting, and logging.
- Each has a single responsibility.
- `fetch.py` stays untouched — no risk of breaking existing functionality.
- `output.py` can be tested independently with sample JSON.
- `log_conditions.py` can be deleted after the 2-week logging phase.

---

## 3. First-Run Setup

### Config file

- **`settings.json`** stored in the skill directory.
- Contains: `{ "location": "...", "units": "..." }`

### First-run flow (mandatory prompt)

1. Skill is invoked.
2. Agent checks for `settings.json`.
3. If missing, **agent prompts user in chat** (per SKILL.md instructions):
   - "What location do you want the weather forecast for?"
   - "Which units do you prefer? Celsius or Fahrenheit?"
4. Agent normalizes the location response (e.g., "NYC" → "New York, NY, USA").
5. Agent writes `settings.json` with the values.
6. `output.py` runs, reads config, fetches forecast, returns formatted output.

### Defaults (fallback only)

If the user gives an unparseable location or the script can't determine it:
- **Default location:** Chicago, IL, USA
- **Default units:** Fahrenheit

User can edit `settings.json` manually to fix later.

### Changing settings later

- Agent should support updating `settings.json` on user request (e.g., "Change my weather location to London").
- No dedicated CLI command needed — handled through the skill's chat interface.

---

## 4. Emoji Mapping

### Problem

The Weather Underground API sometimes omits emoji fields for certain conditions. The text labels are always present, but the emoji may be `null`.

### Solution: Two-phase approach

**Phase 1 — Data gathering (2 weeks)**
- New temporary script: `log_conditions.py`
- Cron runs shortly after fetch cron completes.
- Reads `10-day-weather.json`, extracts per-day:
  ```json
  {
    "emoji": "🌕",
    "date_us": "Sun 8/23",
    "narrative": "Mostly clear. Lows overnight in the low 60s."
  }
  ```
- Appends to `condition-log.jsonl` (durable, append-only log).
- Runs for ~2 weeks to collect a representative dataset.

**Phase 2 — Build the map**
- Review the log: identify unique condition narratives.
- Group similar conditions (e.g., "Rain", "Light Rain", "Showers" → 🌧️).
- Build a `CONDITION_EMOJI_MAP` dictionary in `output.py`.
- Pattern: if API emoji is missing, look up the narrative text and assign a default.

**Phase 3 — Cleanup**
- Delete `log_conditions.py` and its cron entry.
- The emoji mapping in `output.py` remains as the permanent solution.

### Mapping strategy (preliminary)

Common condition groupings (to be refined with real data):
- "sun" → ☀️
- "rain" / "shower" → 🌧️
- "cloud" / "overcast" → ☁️
- "snow" → ❄️
- "storm" / "thunder" → ⛈️
- "fog" / "mist" → 🌫️
- "wind" → 🍃

---

## 5. Output Format

### Template-based architecture

Instead of hardcoding the output format in `output.py`, we use simple templates:

```
templates/
  ├── markdown_layout.txt    # Web UI / desktop chat
  └── mobile_layout.txt       # Telegram / small screens
```

- Each template uses simple placeholders (no heavy templating engine like Jinja2).
- `output.py` reads the template, replaces placeholders with data, outputs the result.
- Adding a new platform = add a new template file, no Python changes.

**Placeholder format example:**
```
{DAY} {DATE} {EMOJI} {NARRATIVE} {LOW} {HIGH}
```

### Default templates (V1)

**`templates/markdown_layout.txt`** — for web UI / desktop:
```
{DAY}    {DATE}    {EMOJI}    {NARRATIVE}    {LOW}    {HIGH}
```

**`templates/mobile_layout.txt`** — for Telegram / small screens:
```
{DAY} {DATE} {EMOJI} {NARRATIVE} {LOW}° {HIGH}°
```

Both are simple, single-line-per-day formats. No tables, no CSS, no advanced formatting.

### Format style

- Emoji appears inline with the conditions.
- No "Emoji" column header.
- No separate emoji label.
- Templates define the exact spacing/punctuation per platform.

### Missing values

- If `high_f` is `null` (e.g., today's high has passed), leave the field **blank**.
- No "—", no "N/A", no placeholder text.
- The template engine should handle missing values by omitting them.

**Example (Sunday with no high, markdown template):**
```
Sunday    8/23    🌕    Mostly clear...    63°
```
(No high column value at all.)

### Template selection

- Default: `markdown_layout.txt` (for general use)
- Can be switched via `settings.json` (e.g., `"template": "mobile_layout.txt"`) or per-invocation.

---

## 6. Data Format Changes

### Source field

**Current:**
```json
"source": "Wunderground (public page, app-root-state JSON)"
```

**New:**
```json
"source": "Wunderground"
```

Remove the "(public page, app-root-state JSON)" — it reveals the fetching method unnecessarily.

### fetched_at

- Currently: `2026-08-23T22:30:19.672205+00:00` (ISO 8601 with timezone)
- This is fine to keep for cache metadata. No change required unless we want to simplify to date-only.

### date_us naming

- Field is named `date_us`, implying potential for `date_eu`, `date_iso`, etc.
- This reinforces the decision to start with US-only for V1.
- International date formats deferred.

### Location URL format (V1 — USA only)

```
https://www.wunderground.com/forecast/us/[state_abbreviation]/[city]/[zip]
```

Examples:
- `.../us/nc/pleasant-garden/27313`
- `.../us/il/chicago/60601`

International URL patterns to be researched and added in a future version.

---

## 7. Cron / Automation

### Current state

- Cron runs twice daily to fetch weather data.
- After a while, Ken doesn't use it much.

### For the new skill

- **No cron by default.** The skill is invoked on-demand via chat.
- The existing fetch cron can remain for the cache, but it's separate from the skill usage.
- **Future option:** Offer users the ability to set up their own cron for automatic fetching, but not enabled by default.

---

## 8. ClawHub Publishing Considerations

### Skill scope

- Single-file primary scope: `IDEAS.md` → now `10-day-weather.json` + `settings.json`.
- External writes to be documented or opt-in: `condition-log.jsonl` (temporary), `settings.json` (config).

### SKILL.md clarity

- Lead description should be self-explanatory (like the README).
- Trigger phrases should be explicit, not overly broad.
- File write scope should be clear (config file, cache file).

### Output consistency

- No internal reasoning in output.
- No extra commentary.
- Just the forecast, formatted consistently.

---

## 9. Deferred / Future

- International location support (i18n, URL patterns for other countries).
- Multiple date format options (`date_us`, `date_eu`, etc.).
- User-facing cron setup as an optional feature.
- More granular emoji mapping (e.g., "Mostly Sunny" vs "Partly Sunny").

---

## 10. Summary of Files to Create/Modify

| File | Action |
|------|--------|
| `output.py` | **Create** — reads JSON, applies emoji mapping, formats to markdown |
| `log_conditions.py` | **Create (temporary)** — logs conditions for 2-week emoji data gathering |
| `settings.json` | **New file** — user config (location, units) |
| `fetch.py` | **No changes** — leave as-is |
| `10-day-weather.json` | **No changes** to structure (minor: source field cleanup) |
| `SKILL.md` | **Update** — add first-run setup instructions, output format spec, trigger phrases |
| `condition-log.jsonl` | **New file** (temporary) — emoji data log |

---

*End of mini-spec.*
