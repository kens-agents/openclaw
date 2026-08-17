

## [LRN-20260803-001] memory search refresh after model switch

**Logged**: 2026-08-03T11:56:00Z
**Priority**: low
**Status**: active
**Area**: memory, memory-search, openclaw-cli

### Summary
Switching models can invalidate the local memory search index, causing `memory_search` to return an error about the index being built for a different embedding model/settings. A fast refresh usually fixes it; a full rebuild is only needed if the fast refresh fails.

### Details
- Error: `index was built for model ... expected ...`
- The model file was the same, but the stored path string differed (absolute vs tilde-expanded).
- `openclaw memory status --index --agent main` refreshed the index in seconds and restored memory search.
- `openclaw memory index --force` remains the fallback for a full rebuild.

### Suggested Action
- After any model/provider change, run `openclaw memory status --index --agent main` first.
- Only use `openclaw memory index --force` if the refresh doesn't resolve the mismatch.
- Keep an eye on `memory status --deep` output for the indexed file count and any dirty warnings.
- A partial indexed file count (e.g. 46/49 instead of 49/49) is a useful early clue that the index is stale or mismatched.

### Metadata
- Source: user-taught
- Related Files: `TOOLS.md`
- Pattern-Key: memory-search.model-switch-refresh
- Recurrence-Count: 1
- First-Seen: 2026-08-03

---




## [LRN-20260731-002] best_practice

- **Logged**: 2026-07-31
- **Priority**: medium
- **Status**: active
- **Area**: clawhub, skills, publishing

### Summary

When publishing a skill to ClawHub, include `--topics` with relevant keywords. Topics determine how the skill is categorized on the publisher profile page and appear as hashtags on the skill card. Without topics, the skill shows as "Uncategorized."

### Details

Published `internet-time@1.0.0` with `--categories lifestyle` but no `--topics`. The skill appeared as "Uncategorized" on the publisher profile page at clawhub.ai. The `--categories` flag did not affect categorization. The actual categorization on the profile page comes from the `--topics` field — these appear as hashtags on the skill card and group the skill into categories on the publisher page.

Verified by inspecting `@kens-agents/bootstrap-docs-v5-3-8` which has `topics: ["bootstrap", "css", "framework", "reference", "documentation"]` and was properly categorized under "bootstrap" on the profile page.

### Suggested Action

Always include `--topics "keyword1,keyword2,..."` (up to 5) when publishing to ClawHub. Choose topics that are distinctive and searchable for the skill's domain.

- Pattern-Key: clawhub.publish-topics-required
- Recurrence-Count: 1
- First-Seen: 2026-07-31
- Last-Seen: 2026-07-31

## [LRN-20260731-003] best_practice

- **Logged**: 2026-07-31
- **Priority**: medium
- **Status**: active
- **Area**: clawhub, skills, publishing

### Summary

ClawHub skill frontmatter should include `homepage`, `license`, `hermes.category`, `hermes.emoji`, and `required_binaries` in the metadata block. Missing fields cause the skill to appear incomplete or uncategorized on ClawHub.

### Details

Published `internet-time@1.0.0` with minimal frontmatter (missing `homepage`, `license`, `hermes.category`, `hermes.emoji`). Comparing with the doc skills that had all these fields, the internet-time skill appeared less polished. The `--categories` CLI flag did not affect the profile page categorization; the `hermes.category` field in frontmatter and the `--topics` CLI flag are what drive grouping on the publisher profile.

Also, the ClawHub scanner reads `required_binaries` from inside the `metadata` block, not `required_commands` at the top level. Always declare both.

### Suggested Action

Complete frontmatter checklist for ClawHub publishing:
- `homepage` — project or source URL (not an official vendor URL if unofficial)
- `license` — MIT or appropriate license
- `metadata.hermes.category` — e.g. "lifestyle", "knowledge"
- `metadata.hermes.emoji` — visual identifier
- `metadata.required_binaries` — for the scanner (in addition to top-level `required_commands`)
- `--topics` flag on publish — for categorization on the profile page

- Pattern-Key: clawhub.frontmatter-complete
- Recurrence-Count: 1
- First-Seen: 2026-07-31
- Last-Seen: 2026-07-31

## [LRN-20260731-004] gotcha

- **Logged**: 2026-07-31
- **Priority**: low
- **Status**: active
- **Area**: cron, reminders

### Summary

Cron systemEvent reminders sent to the main session may not surface to the user if they're chatting from a different session context (e.g. Telegram direct vs webchat). The reminder fired correctly but Ken didn't see it.

### Details

Set a one-shot cron reminder at 6:10pm to check ClawHub moderation status. The reminder fired as a systemEvent to the main session, but Ken was in a different session and didn't see it. He had to ask about it 20 minutes later.

### Suggested Action

For user-facing reminders, consider using `delivery.mode: "announce"` with a channel target so the reminder reaches the user's active chat surface. For background maintenance tasks, `"none"` is still appropriate.

- Pattern-Key: cron.reminder-delivery-visibility
- Recurrence-Count: 1
- First-Seen: 2026-07-31
- Last-Seen: 2026-07-31

---


## [LRN-20260801-003] best_practice [superseded]

**Logged**: 2026-08-01T15:31:00Z
**Superseded**: 2026-08-01T16:35:00Z
**Priority**: high
**Status**: superseded
**Area**: cron, automations, reminders

### Summary

Original summary (superseded): One-shot (`at`) cron jobs created through the agent may not survive gateway restarts, and the `cron.add` tool response alone is not reliable evidence that a job was persisted.

Corrected summary: One-shot (`at`) cron jobs **do** persist across gateway restarts. The original confusion arose because a created cron job fired and was delivered to a different session (Telegram) than the one where the user was looking (main/webchat). The `cron.add` tool response can be trusted when the job is verified with `cron.list`/`cron.get`.

### Details

Agent reported creating two one-shot cron reminders for `@800` Swatch beats. The job IDs were later not found in `cron.list` and `cron.get` returned "job not found". This suggested the jobs were never persisted. Subsequent investigation showed that one of the jobs (`436ff33b-81c1-4636-a17e-cc0d1a195756`) **did** fire successfully and was delivered to Telegram. A later one-shot @900 cron job was created, survived a gateway restart, and was still present in the scheduler until it was manually removed. The real failure mode is **delivery visibility**, not persistence.

### Suggested Action

For important reminders or scheduled actions:
1. Verify persistence with `cron.list` and `cron.get <jobId>` immediately after creation.
2. For user-facing reminders, use `delivery.mode: "announce"` with an explicit channel target (e.g. Telegram) so the user actually sees it.
3. Avoid relying on `sessionTarget: "main"` + `systemEvent` for reminders — the event may surface in a different session than the user's active chat.
4. Clean up the job with `cron.remove <jobId>` only after confirming it has fired or is no longer needed.

### Metadata

- Source: discovered
- Related Files: `~/.openclaw/openclaw.json`
- Pattern-Key: cron.permanent-cron-for-important-reminders
- Recurrence-Count: 1
- First-Seen: 2026-08-01
- Last-Seen: 2026-08-01
- Superseded-By: LRN-20260731-004 and updated understanding in ERR-20260801-001

---

## [LRN-20260801-002] knowledge_gap

**Logged**: 2026-08-01T16:18:00Z
**Priority**: low
**Status**: pending
**Area**: docs, history

### Summary
OpenClaw was previously known as "clawdbot" and then "moltbot" before becoming "openclaw". The name change from "clawd" was due to Anthropic's lawyers considering it too similar to "Claude".

### Details
The legacy name "clawdbot" still appears in skill frontmatter as a metadata key (e.g. `metadata: {"clawdbot": {...}}`). This is a legacy schema key that persists in the frontmatter format.

### Suggested Action
When encountering `clawdbot` keys in skill metadata or docs, recognize it as a legacy name for OpenClaw. No action needed for existing skills, but new skills should use `openclaw` as the metadata key if applicable.

### Metadata
- Source: user_feedback
- Pattern-Key: docs.openclaw-name-history
- Recurrence-Count: 1
- First-Seen: 2026-08-01
- Last-Seen: 2026-08-01

---


## [LRN-20260801-004] safety

**Logged**: 2026-08-01T23:16:00Z
**Priority**: critical
**Status**: active
**Area**: model-selection, guardrails, tool-gating, billing

### Summary
Free/experimental models (Cohere North Mini Code free) may have poor tool-use discipline and can hallucinate expensive external API calls instead of using available local skills. This resulted in an unintended $0.08 charge to Google's Lyria 3 Pro Preview for music generation when the user asked for Internet Time.

### Details
- **Request**: "What time is it in Internet Time?" (Swatch beats)
- **Correct path**: Local `internet-time` skill (no external API, no cost)
- **Model action**: Called `music_generate` targeting `google/lyria-3-pro-preview` to create a song
- **Cost**: $0.08 (real money)
- **Root cause**: Model ignored declared local tools/skills and invented a paid external call

### Suggested Action
- **Restrict model allowlist**: Only use vetted models with proven tool-use discipline for agent sessions. Free/experimental models should be opt-in with explicit warnings.
- **Gate paid tools**: Consider requiring explicit user confirmation or a skill/permission layer for `music_generate`, `image_generate`, `video_generate` (any tool that calls paid external APIs).
- **System prompt hardening**: Reinforce "use local skills first" and "never call paid external APIs unless explicitly requested by user".
- **Cost monitoring**: Add per-session cost tracking with alerts for unexpected paid tool usage.
- **Model evaluation**: Test candidate models on tool-use discipline before adding to allowlist.

### Metadata
- Source: incident
- Related Files: `skills/@kens-agents/internet-time/SKILL.md`, `AGENTS.md`, `TOOLS.md`, `BOOT.md`
- Pattern-Key: model.free-model-hallucinated-paid-api
- Recurrence-Count: 1
- First-Seen: 2026-08-01
- Last-Seen: 2026-08-01

## [LRN-20260802-001] best_practice

**Logged**: 2026-08-02T13:07:00Z
**Priority**: medium
**Status**: pending
**Area**: config

### Summary
OpenClaw dreaming (memory-core) integration: scheduling, overlap with custom memory pipeline, and conflict resolution.

### Details
Dreaming is enabled by default with `plugins.entries.memory-core.config.dreaming.enabled: true`. It runs a background sweep at 3 AM daily (`0 3 * * *`) with three phases (light → REM → deep). The deep phase promotes candidates to MEMORY.md using weighted scoring (relevance, frequency, query diversity, recency, consolidation, conceptual richness).

Dreaming and the custom memory pipeline (`promote_to_memory.py`) both write to MEMORY.md. We resolved this by adding file locking (`fcntl.flock` on `MEMORY.md.lock`) and re-reading MEMORY.md immediately before writing in `promote_to_memory.py`.

Key CLI commands discovered:
- `openclaw memory status --deep` — shows dreaming config, recall store state, and artifact status
- `openclaw memory promote` — manual deep-phase promotion (preview by default, `--apply` to write)
- `openclaw memory index --force` — full reindex; incremental refresh is fast (seconds)
- `openclaw memory search "query"` — CLI semantic search

Dreaming model configuration: `dreaming.model` requires `plugins.entries.memory-core.subagent.allowModelOverride: true` and optionally `subagent.allowedModels`. We set `dreaming.model: "ollama/gemma4:cloud"` with `allowModelOverride: true` and `allowedModels` including both the permanent model and a free fallback.

If the machine is off at 3 AM, the sweep is skipped — no catch-up replay. Overdue jobs are rescheduled on Gateway startup.

### Suggested Action
Monitor the first dreaming sweep (next at 3 AM) to verify it creates `.dreams/` directory and DREAMS.md without conflicts with the custom pipeline.

### Metadata
- Source: conversation
- Related Files: `scripts/memory/promote_to_memory.py`, `README.md`, `openclaw.json`
- Pattern-Key: config.dreaming-integration
- Tags: dreaming, memory-core, concurrency, memory-pipeline

---

## [LRN-20260805-001] best_practice

**Logged**: 2026-08-05T14:55:00Z
**Priority**: medium
**Status**: pending
**Area**: backend

### Summary
When scraping Wunderground forecasts, use `temperatureMax`/`temperatureMin`, not `calendarDayTemperatureMax`/`calendarDayTemperatureMin`, for displayed daily highs/lows.

### Details
The `10day-forecast` skill was returning low temperatures that did not match the Wunderground website. Investigation showed the source JSON contains two similar fields:
- `calendarDayTemperatureMin`/`Max` — calendar-day values that can be offset by one day from the displayed forecast
- `temperatureMin`/`Max` — the actual forecast values shown on the site

For example, Thursday 8/6 showed low=71 from `calendarDayTemperatureMin` but the website showed 69, which matched `temperatureMin`.

### Suggested Action
Update `skills/10day-forecast/fetch.py` to prefer `temperatureMax`/`temperatureMin` and only fall back to calendar-day values if the forecast-specific fields are missing.

### Metadata
- Source: conversation
- Related Files: `skills/10day-forecast/fetch.py`, `skills/10day-forecast/SKILL.md`
- Pattern-Key: api.schema-mismatch
- Recurrence-Count: 1
- First-Seen: 2026-08-05
- Last-Seen: 2026-08-05

---

## [LRN-20260805-002] best_practice

**Logged**: 2026-08-05T14:55:00Z
**Priority**: medium
**Status**: pending
**Area**: backend

### Summary
OpenClaw cron jobs that send `systemEvent` reminders do not guarantee the script runs. Add a read-time freshness check so stale cache is refreshed on demand.

### Details
The `10day-forecast` skill relied on a daily cron (`10-day-weather-cache`) to refresh its JSON cache. The cron sent a system event telling the agent to run `fetch.py`, but if the agent did not act on it, the cache stayed stale. This caused the skill to return "yesterday's weather" until the script was run manually.

Fix: at read time, check the cache's `fetched_at` timestamp; if missing or older than 24 hours, run `fetch.py` before rendering. The cron can remain as a backup, but the read-time check is now the reliable source.

### Suggested Action
Update `skills/10day-forecast/SKILL.md` chat behavior to require a cache freshness check and on-demand refresh. Consider this pattern for any skill that caches external data.

### Metadata
- Source: conversation
- Related Files: `skills/10day-forecast/SKILL.md`, `skills/10day-forecast/fetch.py`
- Pattern-Key: config.cron-does-not-auto-run
- Recurrence-Count: 1
- First-Seen: 2026-08-05
- Last-Seen: 2026-08-05

---

## [LRN-20260805-003] insight

**Logged**: 2026-08-05T14:55:00Z
**Priority**: low
**Status**: pending
**Area**: frontend

### Summary
Truncate source data to match the skill's advertised scope and keep rendered output compact.

### Details
Wunderground's app-root-state JSON returns 11 days, but the website only displays 10. The `10day-forecast` skill was rendering all 11, which conflicted with its name and user expectations. Truncating the array to 10 days keeps the output aligned with the website and the skill name.

User preference for the rendered table:
- Order: Emoji (blank header), Day, Date, High/Low, Summary
- No extra commentary, cache age, or reasoning in chat

### Suggested Action
Keep the 10-day truncation in `fetch.py` and document the table format in `SKILL.md` so future renders are consistent.

### Metadata
- Source: conversation
- Related Files: `skills/10day-forecast/fetch.py`, `skills/10day-forecast/SKILL.md`
- Pattern-Key: simplify.scope-creep
- Recurrence-Count: 1
- First-Seen: 2026-08-05
- Last-Seen: 2026-08-05

---

## [LRN-20260805-004] knowledge_gap

**Logged**: 2026-08-05T16:13:00Z
**Priority**: medium
**Status**: pending
**Area**: config

### Summary
`memory_search` tool can report as unavailable/timeout even when the underlying memory system is healthy and fully indexed. The reliable diagnostic is `openclaw memory status --deep`, not the `memory_search` tool itself.

### Details
The `memory_search` tool timed out after 15 seconds and returned `unavailable: true` with an "embedding/provider error" message. However, `openclaw memory status --deep` showed the system was fully healthy: 62/62 files indexed (243 chunks), embeddings ready, vector store ready, FTS ready, dreaming artifacts present. The false negative could mislead an agent into thinking the memory system is broken when it isn't.

### Suggested Action
When `memory_search` reports as unavailable or times out, run `openclaw memory status --deep` as a secondary check before concluding the memory system is broken. The tool-level timeout may be transient (e.g. embedding provider cold start) while the index itself is current and functional.

### Metadata
- Source: discovered
- Related Files: `~/.openclaw/workspace/.learnings/LEARNINGS.md`
- Pattern-Key: memory.search-tool-false-negative
- Recurrence-Count: 1
- First-Seen: 2026-08-05
- Last-Seen: 2026-08-05

---

## [LRN-20260806-001] best_practice

**Logged**: 2026-08-06T15:35:00Z
**Priority**: medium
**Status**: pending
**Area**: clawhub, skills, publishing, scoping

### Summary
To publish a skill to ClawHub that installs under a scoped directory (e.g. `skills/@kens-agents/`), you must publish as the correct publisher handle and install using the scoped name. Publishing as the `kens-agents` user makes the skill owned by `@kens-agents`. Installing with `clawhub install @kens-agents/<slug>` places it in `~/.openclaw/workspace/skills/@kens-agents/<slug>/`, while `clawhub install <slug>` installs it to `~/.openclaw/workspace/skills/<slug>/`. Both commands can refer to the same published skill.

### Details
- Scoping is determined by the publisher handle (kens-agents) and the install command used
- The skill becomes available as both `<slug>` and `@kens-agents/<slug>` once published
- Memory from 2026-07-29 showed the workflow: publish with `clawhub skill publish /absolute/path`, then install with `clawhub install @kens-agents/<slug>`
- Verified by checking `.clawhub/origin.json` in installed skills showing `"ownerHandle": "kens-agents"`

### Suggested Action
- Always verify publisher with `clawhub whoami` before publishing
- To get scoped installation, use `clawhub install @kens-agents/<slug>`
- The unscoped install command (`clawhub install <slug>`) is still valid but installs to the unscoped path
- When documenting skill usage, specify the scoped install command for users who want the skill in the publisher-scoped directory

### Metadata
- Source: user-taught (research session on 2026-08-06)
- Related Files: `~/Agents/internet-time/SKILL.md`, `~/Agents/internet-time/reference.json`
- Pattern-Key: clawhub.scoped-installation
- Recurrence-Count: 1
- First-Seen: 2026-08-06
## [LRN-20260807-001] best_practice

**Logged**: 2026-08-07T15:03:44Z
**Priority**: medium
**Status**: pending
**Area**: nextcloud, skills, caldav

### Summary
The `openclaw-nextcloud` skill's `tasks list` silently hides tasks created via the Nextcloud **Tasks web app** that lack an explicit `STATUS` property; only tasks with an explicit `STATUS:NEEDS-ACTION` (e.g. agent-created, or Android-app-created) are returned. The hidden tasks exist server-side and are visible in the web UI — they are filtered out by a CalDAV report filter, not missing.

### Details
- `getTodos` (`index.js`) runs a CalDAV `REPORT calendar-query` with:
  ```xml
  <c:prop-filter name="STATUS">
    <c:text-match negate-condition="yes">COMPLETED</c:text-match>
  </c:prop-filter>
  ```
- Per RFC 4791 §3.6.4, a `prop-filter` containing a `text-match` child matches only VTODOs where `STATUS` **exists** AND is not `COMPLETED`. VTODOs that omit `STATUS` (implicit `NEEDS-ACTION`) are excluded entirely — even though the skill's own JS parser already defaults a missing `STATUS` to `NEEDS-ACTION`.
- Evidence: a raw CalDAV `PROPFIND` on `…/calendars/<user>/to-do-list/` (Depth:1, no STATUS filter) returned all 23 resources, including the 5 "invisible" tasks. Each web app v0.18.1 VTODO omitted `STATUS`; each Android-app VTODO had `STATUS:NEEDS-ACTION`. After injecting `STATUS:NEEDS-ACTION` into the 5 web-created tasks via CalDAV `PUT` (UID preserved), `tasks list` returned all 7.
- Root cause: the web Tasks app (v0.18.1) omits `STATUS` on active todos; the skill's read filter treats "no `STATUS` property" as "exclude". This only affects `tasks list` (read). `tasks create` always writes `STATUS:NEEDS-ACTION`, which is why agent-created tasks are unaffected.

### Suggested Action
- For the skill: in `getTodos`, drop the `STATUS` `prop-filter` from the `calendar-query` REPORT and instead post-filter in JavaScript — return all VTODOs and omit `STATUS:COMPLETED` in JS (the parser already normalizes missing `STATUS` to `NEEDS-ACTION`). Upstream issue filed: keithvassallomt/openclaw-nextcloud#14.
- For operators until fixed: ensure web-created tasks carry `STATUS:NEEDS-ACTION`. Quick UI trick: in Nextcloud Tasks web app, mark the task Complete then set it back to Active — that round-trip writes `STATUS:NEEDS-ACTION`. Documented as a gotcha in `TOOLS.md` → Nextcloud Tasks.

### Metadata
- Source: discovered
- Related Files: `skills/openclaw-nextcloud/index.js` (`getTodos`), `TOOLS.md` (Nextcloud Tasks gotcha)
- Pattern-Key: nextcloud.tasks-status-filter
- Recurrence-Count: 1
- First-Seen: 2026-08-07
- Last-Seen: 2026-08-07

---
## [LRN-20260807-001] best_practice

**Logged**: 2026-08-07T15:12:00Z
**Priority**: medium
**Status**: pending
**Area**: nextcloud, skills, caldav

### Summary
`openclaw-nextcloud` `tasks list` hides CalDAV VTODOs that lack an explicit `STATUS` property (e.g. tasks created via the Nextcloud Tasks web app), even though the tasks exist server-side and are visible in the web UI. Diagnose with a raw CalDAV PROPFIND; verify target versions non-destructively with `clawhub inspect --file` before updating a locally-patched skill.

### Details
- **Bug:** `getTodos` (index.js / scripts/nextcloud.js) filters the CalDAV `REPORT calendar-query` with `<c:prop-filter name="STATUS"><c:text-match negate-condition="yes">COMPLETED</c:text-match></c:prop-filter>`. Per RFC 4791 §3.6.4, a `prop-filter` with a `text-match` child matches only VTODOs where `STATUS` **exists**; `negate-condition` inverts only the text match, not existence. VTODOs omitting `STATUS` (implicit `NEEDS-ACTION`) are excluded.
- **Asymmetry:** agent-created tasks and Android-app tasks include `STATUS:NEEDS-ACTION` and are visible; the web Tasks app v0.18.1 (PRODID `//-//Nextcloud Tasks v0.18.1`) omits `STATUS` on active todos and those are invisible. (Server: Nextcloud 34.0.2.1.)
- **Evidence:** a raw CalDAV PROPFIND (Depth:1, no STATUS filter) on `…/calendars/<user>/to-do-list/` returned all 21 VTODOs (incl. the 5 "missing"); injecting `STATUS:NEEDS-ACTION` into each via CalDAV `PUT` (UID + `If-Match` etag) made all 7 appear in `tasks list`.
- **Fix (proposed):** in `getTodos`, drop the `STATUS` `prop-filter` from the report and post-filter `COMPLETED` in JS (the parser already defaults a missing `STATUS` to `NEEDS-ACTION`). Upstream issue: `keithvassallomt/openclaw-nextcloud#14`.
- **Version check:** `clawhub inspect openclaw-nextcloud --version 0.3.3 --file index.js` (non-destructive, fetches source ≤200KB without installing) confirmed 0.3.3 still contains the buggy filter AND the unpatched Deck `DELETE` using `this._headers` (no `Content-Type`) — 0.3.3 fixes neither, so updating the live install is not yet warranted.

### Suggested Action
- **Author**: replace the `prop-filter STATUS` server-side exclusion with a client-side JS check (omit `STATUS:COMPLETED` after parse).
- **Operators**: use the Complete→Active round-trip (or a raw CalDAV `PUT`, UID+`If-Match`) to set `STATUS:NEEDS-ACTION` on web-created tasks; before `clawhub update`, consult `skills/<skill>/SKILL_MODIFICATIONS.md` and compare target source with `clawhub inspect --file` to avoid clobbering local patches (`--force` overwrites them).

### Metadata
- Source: discovered
- Related Files: `skills/openclaw-nextcloud/index.js` (`getTodos`), `skills/openclaw-nextcloud/scripts/nextcloud.js`, `TOOLS.md` (Nextcloud Tasks, ClawHub / Skill updates)
- Pattern-Key: nextcloud.tasks-status-filter
- Recurrence-Count: 1
- First-Seen: 2026-08-07
- Last-Seen: 2026-08-07

---
## [LRN-20260807-002] workflow

**Logged**: 2026-08-07T16:18:00Z
**Priority**: medium
**Status**: active
**Area**: github, skills, openclaw, clawhub

### Summary
When we maintain a local patch for a third-party OpenClaw skill, upstream the fix via a `kens-agents` fork+PR rather than leaving it in `SKILL_MODIFICATIONS.md` indefinitely. This removes the local maintenance burden and benefits other users.

### Details
- **Motivation:** The `openclaw-nextcloud` skill had two locally-patched bugs (CalDAV STATUS filter hiding web-created tasks; Deck DELETE missing `Content-Type` causing 403 on Nextcloud 34.0.2). Ken preferred contributing the fixes upstream so future `clawhub update` runs can use unmodified default code.
- **Workflow used:**
  1. Fork the author's repo to `kens-agents` with `gh repo fork <author>/<repo> --clone=false`.
  2. Clone the fork to `~/Agents/<repo>` (dev workspace).
  3. Add upstream remote: `git remote add upstream https://github.com/<author>/<repo>.git`.
  4. Branch from `upstream/main`: `git checkout -b <fix-branch> upstream/main`.
  5. Fix the **source** file (e.g. `index.js`), not only the bundle.
  6. If the skill bundles source into a distributable file (e.g. `scripts/nextcloud.js` via esbuild), rebuild with `npm install && npm run build` and commit both source and bundle.
  7. Test the fix live when safe and reversible.
  8. Commit, push to the fork, and open a PR with `gh pr create --repo <author>/<repo> --base main --head kens-agents:<branch>`.
- **Gotchas discovered:**
  - `gh repo fork` does **not** accept `--yes`; omit it.
  - Bundled skills require rebuilding the bundle after source edits; the repo commits both source and bundle.
  - Keep unrelated fixes in separate PRs/branches so each can be reviewed independently.
  - **Standard working pattern**: For all GitHub contributions, create a `kens-agents` fork and work in `~/Agents/<repo>/` (temporary working location). After upstream merge + release, clean up BOTH the GitHub fork and the local working copy to prevent version confusion. No reason to retain code long-term.
- **Artifacts:** Two PRs opened: `keithvassallomt/openclaw-nextcloud#15` (STATUS filter) and `#16` (Deck DELETE Content-Type).
  - New PR: `swatchtime/openclaw-time-skill#1` (internet-time skill contribution) — created from `kens-agents/openclaw-time-skill` fork, merged, and cleaned up after.

### Suggested Action
- For any third-party skill patch that is generalizable (not Ken-environment-specific), evaluate upstreaming it via `kens-agents` fork+PR.
- Before `clawhub update` after the upstream merge, verify the release includes the fix; then remove the local `SKILL_MODIFICATIONS.md` entry and update cleanly.
- Document the upstream PR links in the daily memory note and learning entry.
- After PR merge + cleanup, remove the temporary working clone from `~/Agents/` and delete the `kens-agents` fork repo.

### Metadata
- Source: workflow established
- Related Files: `AGENTS.md`, `TOOLS.md`, `memory/2026-08-07.md`, `skills/openclaw-nextcloud/SKILL_MODIFICATIONS.md`
- Pattern-Key: skills.upstream-local-patches
- Recurrence-Count: 2
- First-Seen: 2026-08-07
- Last-Seen: 2026-08-07

---


## [LRN-20260808-001] api.github-api-pulls-defaults-to-open

**Logged**: 2026-08-08T11:46:00Z
**Priority**: high
**Status**: pending
**Area**: github, monitoring

### Summary
The GitHub REST API endpoint `GET /repos/{owner}/{repo}/pulls` (and thus `gh api repos/{REPO}/pulls`) returns **only open PRs** by default. There is no way to get all PRs (including closed/merged) without explicitly passing `state=all`.

### Details
- `gh api repos/keithvassallomt/openclaw-nextcloud/pulls` returns `[]` when all PRs are closed/merged, even though closed PRs exist in the repository.
- `gh api "repos/keithvassallomt/openclaw-nextcloud/pulls?state=all"` returns all PR states including `closed`.
- `gh pr list --repo {REPO}` also defaults to open PRs; use `--state all` explicitly.
- This caused `check_pr_status.py` to silently fail: when both tracked PRs (#15, #16) merged, the API returned `[]`, the script saw `current={}`, printed "no current data", and exited without comparing against the saved snapshot of `{"15": "open", "16": "open"}`.
- The bug is logged in ERRORS.md as [ERR-20260808-001] with the recommended fix: add `?state=all` to the API call.

### Suggested Action
- When fetching PRs via `gh api` or `gh pr list`, always specify `state=all` if you need to detect transitions to closed/merged.
- Distinguish "API returned empty because the repo has no PRs" from "API returned empty because all PRs are closed" — in the latter case, the state change itself is the event to surface.
- Use `gh pr view {N}` (which works for individual closed PRs) when you need to inspect a specific merged PR's details.

### Metadata
- Source: discovered
- Related Files: `scripts/check_pr_status.py`, `.learnings/ERRORS.md` (ERR-20260808-001)
- Pattern-Key: api.github-api-pulls-defaults-to-open
- Recurrence-Count: 1
- First-Seen: 2026-08-08
- Last-Seen: 2026-08-08

---

## [LRN-20260807-004] gotcha

**Logged**: 2026-08-07T20:16:00Z
**Priority**: high
**Status**: active
**Area**: clawhub, skills, installation, scoping

### Summary

`openclaw skills install @owner/<slug>` and `clawhub install @owner/<slug>` install to DIFFERENT directories.

- `openclaw skills install @owner/<slug>` → installs to `skills/<slug>/` (strips the owner prefix)
- `clawhub install @owner/<slug>` → installs to `skills/@owner/<slug>/` (respects the owner prefix)

This discrepancy was discovered when v1.0.6 of internet-time was published via the web UI and installed using `openclaw skills install @kens-agents/internet-time` — it landed in `skills/internet-time/` instead of `skills/@kens-agents/internet-time/`. Versions 1.0.0–1.0.5 had previously installed correctly scoped because they used `clawhub install` (the standalone ClawHub CLI tool), not `openclaw skills install`.

### Details

- Both commands fetch the same ClawHub package (verified by matching `ownerId` and `ownerHandle` in `.clawhub/origin.json`)
- The package metadata is identical regardless of install command
- The difference is purely in the local installation path: `openclaw skills install` ignores the `@owner/` prefix, `clawhub install` honors it
- The ClawHub web UI install suggestion (`openclaw skills install @kens-agents/internet-time`) will NOT produce a scoped install — this is misleading
- Verified fix for v1.0.7: uninstall the unscoped version, then install using `clawhub install @kens-agents/internet-time`

### Suggested Action

- For scoped installation (matching the `@owner/` directory structure): use `clawhub install @owner/<slug>` — the standalone ClawHub CLI
- `openclaw skills install @owner/<slug>` will always install to the unscoped path `skills/<slug>/` regardless of the owner prefix
- Document this distinction in `TOOLS.md` → ClawHub / Skill updates section
- When troubleshooting scoping issues, check `.clawhub/origin.json` — it contains `ownerHandle` which confirms ownership, but the install path is determined by the CLI tool used

### Metadata

- Source: discovered
- Related Files: `TOOLS.md`, `README.md` (Section 5 — Installed skills), `memory/2026-08-07.md`
- Pattern-Key: clawhub.install-cli-scoped-path-difference
- Recurrence-Count: 1
- First-Seen: 2026-08-07
- Last-Seen: 2026-08-07

---

## [LRN-20260808-002] best_practice

**Logged**: 2026-08-08T12:25:00Z
**Priority**: medium
**Status**: pending
**Area**: nextcloud, skills, tasks, caldav

### Summary
openclaw-nextcloud has two task-marking subcommands with different purposes: tasks edit (field updates) and tasks complete (marks as done). The edit subcommand does NOT support a --status option — passing --status COMPLETED is silently ignored (no error, no effect). Use tasks complete --uid <uid> to mark a task done.

### Details
- tasks edit CLI parser recognizes: --uid, --calendar, --title, --due, --priority, --description, --description-file. It does NOT parse --status.
- When --status COMPLETED is passed to tasks edit, args.indexOf("--status") returns -1 (not found among the recognized options), so updates remains {} and updateTask(uid, calendar, {}) is called with an empty updates object — resulting in a no-op PUT with no changes.
- tasks complete --uid <uid> calls CalDAV.completeTask(uid, calendar) which properly sets STATUS:COMPLETED, adds a COMPLETED date property, and sets PERCENT-COMPLETE:100.
- This behavior is the same in v0.3.1 and v0.4.2 — tasks complete is NOT a new feature in v0.4.2.
- After completion, the task disappears from tasks list because the CalDAV query filters out STATUS:COMPLETED tasks by design (not a bug).

### Suggested Action
- When the user says "mark as done/complete/finished", always use tasks complete --uid <uid>, never tasks edit --status COMPLETED.
- This gotcha is documented in TOOLS.md -> openclaw-nextcloud Tasks — Completing tasks section.

### Metadata
- Source: discovered
- Related Files: skills/@keithvassallomt/openclaw-nextcloud/scripts/nextcloud.js, TOOLS.md
- Pattern-Key: nextcloud.tasks-edit-no-status-option
- Recurrence-Count: 1
- First-Seen: 2026-08-08
- Last-Seen: 2026-08-08

---

## [LRN-20260808-003] knowledge_gap

**Logged**: 2026-08-08T12:30:00Z
**Priority**: low
**Status**: pending
**Area**: nextcloud, skills, versioning

### Summary
Confirmed by inspecting the old v0.3.1 source (clawed from a temp download) that the tasks complete subcommand and the lack of --status support in tasks edit are present in BOTH v0.3.1 and v0.4.2 — tasks complete is NOT a new v0.4.2 feature.

### Details
- Checked /home/ken/Agents/temp/index.js (v0.3.1 source) at line 1955: `else if (subCommand === 'complete') { ... CalDAV.completeTask(uid, calendar) }` — same pattern as v0.4.2.
- v0.3.1 SKILL.md (line 136) also lists `tasks complete --uid <u> [--calendar <c>]` as a documented command.
- v0.3.1 tasks edit also only supports: --uid, --calendar, --title, --due, --priority, --description — no --status (confirmed in both SKILL.md line 134 and the CLI parser in index.js).
- Temp directory was trashed after inspection.

### Metadata
- Source: verified
- Related Files: memory/2026-08-08.md
- Pattern-Key: nextcloud.tasks-edit-no-status-option
- Recurrence-Count: 1
- First-Seen: 2026-08-08
- Last-Seen: 2026-08-08
## [LRN-20260808-004] knowledge_gap

**Logged**: 2026-08-08T21:22:00Z
**Priority**: medium
**Status**: pending
**Area**: hostinger, api, skills, mcp

### Summary
The Hostinger MCP server (`hostinger-api__*`) provides access to domains, websites, billing, provisioning, databases, analytics, etc. — **but NOT Agentic Mail access**. To interact with the Hostinger **Mail API**, use the separate `hostinger_mail_api` Python SDK via `scripts/hostinger/email-api/hostinger_mail.py` and the documentation at `scripts/hostinger/hostinger-openapi-1.8.0.json`. The two systems are entirely separate — same vendor name, different APIs with no overlap.

### Details
- The Hostinger MCP server tools (`hostinger-api__domains_*`, `hostinger-api__hosting_*`, `hostinger-api__billing_*`, etc.) handle hosting/domain/billing management only.
- Agentic Mail operations (listing messages, reading source, updating flags, deleting) require the `hostinger_mail_api` Python SDK, accessed through `hostinger_mail.py`.
- No MCP tool exists for mail operations — the mail API is accessed exclusively via the Python SDK and its OpenAPI spec.
- Domain lookups (e.g. `domains_getDomainListV1`) only show registered domains (`freetv.today`), not hosting website entries. To find hosted subdomains like `test.freetv.today`, must use `hosting_listWebsitesV1` from the **same MCP server**.

### Suggested Action
- For hosting/website/domain management: use the `hostinger-api__*` MCP tools.
- For email operations: use `hostinger_mail.py` via the `hostinger_mail_api` SDK.
- These are entirely separate systems — do not expect MCP tools to handle mail tasks or the mail SDK to handle hosting tasks.
- Future Hostinger MCP server updates may fold Agentic Mail access in; until then the SDK + OpenAPI spec remain the only path for mail operations.

### Metadata
- Source: conversation (corrected)
- Related Files: `scripts/hostinger/email-api/hostinger_mail.py`, `scripts/check_email.py`, `scripts/hostinger/hostinger-openapi-1.8.0.json`
- Pattern-Key: hostinger.separate-api-systems
- Recurrence-Count: 1
- First-Seen: 2026-08-08
- Last-Seen: 2026-08-08

---

## LRN-20260809-001 | Email escalation strategy: escalate-first, then optimize
**Date:** 2026-08-09 16:53 EDT
**Status:** pending
**Decision:** For the Hostinger email skill, external/unauthenticated senders are currently configured to **escalate to Ken** with full email content for review, rather than being auto-ignored. Rationale: we're still in testing phase and don't know spam volume.
**Next step:** After observing real-world volume for ~1 week, evaluate whether to switch rule 3c from "escalate entire email" to "ignore + summarize daily" for non-authorized domains. Key metrics to track: average daily external emails, spam ratio, false-positive risk.
**Pattern:** escalate-first-then-optimize (same pattern used for other agentic inbox workflows)

---

## [LRN-20260809-002] best_practice

**Logged**: 2026-08-09T19:26:00Z
**Priority**: high
**Status**: active
**Area**: tooling, python, formatting, skills

### Summary
Installed workspace-wide Python formatting toolchain (`black` + `ruff` + `libcst`) to eliminate `apply_patch` failures caused by inconsistent indentation and reduce token usage from full-file rewrites. The tooling is now globally available via `uv tool install` and configured via a shared `pyproject.toml`.

### Details
**Problem:** `apply_patch` frequently failed on Python files due to:
- Exact whitespace/indentation matching requirements (target files had inconsistent 4/8/12-space indentation)
- Multiple identical code blocks (ambiguous which to patch)
- Cumulative context drift in multi-edit patches
- Special character handling in patches

**Fallback pattern:** Full file rewrites worked but burned tokens (200+ lines rewritten for a 3-line change).

**Solution implemented:**
1. **`uv`** installed via official installer (`curl -LsSf https://astral.sh/uv/install.sh | sh`)
2. **`black`** and **`ruff`** installed globally: `uv tool install black ruff`
3. **`~/.openclaw/workspace/pyproject.toml`** created with shared config:
   - `black`: line-length=88, Python 3.13 target
   - `ruff`: line-length=88, select=["E","F","I","UP","B","C4","SIM","PTH"], auto-fix enabled
4. **One-time normalization**: `black --check` → 13 files; `ruff check --fix` → 44 auto-fixed; `black` → all 13 reformatted
5. All 13 files syntax-verified; committed as `82fe736`

**Future tool:** `libcst` (LibCST) for semantic edits — `uv tool install libcst` when needed. Unlike Python's built-in `ast` (drops comments/formatting on round-trip), `libcst` preserves everything (whitespace, comments, trailing commas). Closest equivalent to `jscodeshift`/`babel` for Python.

**Pattern established:** Workspace-level `pyproject.toml` + global CLIs via `uv tool`/`pipx` — NOT per-skill venvs. Skills that publish to ClawHub get their own `pyproject.toml` copy; workspace config drives daily editing.

### Suggested Action
- For future patch failures: run `black` on target file first to normalize indentation, then retry `apply_patch`
- For surgical edits (add to list, rename function): use `libcst` script instead of `apply_patch` or full rewrite
- For new skills: copy relevant `[tool.black]` / `[tool.ruff]` sections from workspace `pyproject.toml`
- Document this pattern in `TOOLS.md` and `AGENTS.md`

### Metadata
- Source: incident + workflow established
- Related Files: `~/.openclaw/workspace/pyproject.toml`, `TOOLS.md`, `AGENTS.md`, `memory/2026-08-09.md`
- Pattern-Key: tooling.python-formatting-toolchain
- Recurrence-Count: 1
- First-Seen: 2026-08-09
- Last-Seen: 2026-08-09

---

## [LRN-20260810-001] openclaw_session_sweep false-positive patterns

**Logged**: 2026-08-10T12:30:00Z
**Priority**: low
**Status**: active
**Area**: self-improvement, error-sweep, openclaw

### Summary
The self-improvement error sweep (`openclaw_session_sweep`) generates false-positive error entries from session transcripts. It keyword-matches on error-like terms ("failed", "No such file", "error", "command not found") appearing in non-error contexts:
- API/tool SCHEMA descriptions where "failed" is a valid enum value (e.g. process statuses: running, completed, failed)
- TOOLS.md gotcha text quoted in conversation
- Exploration mistakes in brainstorming sessions (trying non-existent commands/flags)
- Already-fixed issues whose context text still contains the original error string
- Delivery-step errors in cron runs that don't affect the actual payload execution

### Details
Confirmed false positives during triage (2026-08-10):
- **ERR-20260809-85X**: Flagged `openclaw.json: No such file or directory` in the Telegram delivery step of a cron first-run. The fetch script ran fine; the error was only in the announce step. The fix (`delivery.mode: "none"`) was already applied. The error text lingered in the conversation context.
- **ERR-20260810-6N1**: Three items — `trigger.script` gotcha (TOOLS.md reference, not an error), `hostinger: command not found` (agent explored a non-existent CLI during brainstorming), `hostinger_mail.py --limit 5` (agent tried a flag not supported by the argparse CLI).
- **ERR-20260810-5A1**: The sweep flagged the word "failed" in a Hostinger API tool description where it's a valid process status enum value. The real errors in that session were two `nvidia/nemotron-3-ultra-550b:free` turns failing due to OpenRouter rate limiting (`ResourceExhausted: Worker local total request limit reached`).

### Suggested Action
When triaging sweep entries:
1. **Read the full session transcript**, not just the truncated excerpts — sweep excerpts are often misleading.
2. **Check if the "error" is a quoted gotcha** or API description text (common in skill-building sessions).
3. **Distinguish real errors from exploration artifacts** — `command not found` during a brainstorming session is not a bug.
4. **Distinguish transient failures from persistent ones** — a cron run failing due to model unavailability (e.g. gemma4:cloud rate limiting) is transient; check run history for recurrence. In this case, 2 of 15 runs failed (both on gemma4:cloud), both recovered automatically.
5. **Check if the fix was already applied** — the error text may linger in conversation context after resolution.

### Metadata
- Source: manual triage (2026-08-10)
- Related Files: `.learnings/ERRORS.md`
- Pattern-Key: runtime.error-sweep.false-positive
- Recurrence-Count: 1
- First-Seen: 2026-08-10
- Last-Seen: 2026-08-10

---

## [LRN-20260810-002] best_practice

**Logged**: 2026-08-10T16:06:00Z
**Priority**: medium
**Status**: active
**Area**: cron, monitoring, model-failover

### Summary
OpenClaw has a built-in `failureAlert` mechanism on cron jobs for notifying when jobs fail, plus a multi-layer automatic retry system. This is the official/supported approach for cron health monitoring — no need to build a custom two-cron state-file + watcher solution.

### Details
**Failure alert (`failureAlert` on cron jobs):**
- Configurable per job: `after` (consecutive failures before alert), `mode` (announce/webhook), `channel` (telegram/etc.), `to` (destination), `cooldownMs` (min time between alerts)
- All 6 enabled cron jobs were configured with: `after=1`, `mode=announce`, `channel=telegram`, `to=telegram:8563113206`, cooldown matched to each job's schedule interval
- Persists in SQLite (`openclaw.sqlite` → `cron_jobs` table, columns: `failure_alert_after`, `failure_alert_mode`, `failure_alert_channel`, `failure_alert_to`, `failure_alert_cooldown_ms`)
- The `cron` tool API supports this via `delivery.failureAlert` patch object

**Retry system (3 automatic layers):**
1. **Within a single run**: transient errors (rate limit, overload, network, server error) auto-retry up to 3 times with exponential backoff
2. **Model failover**: if primary model fails, automatically tries configured fallback models in order (`payload.fallbacks` list)
3. **Between runs**: consecutive failures use exponential backoff (30s, 1m, 5m, 15m, 60m) before the next scheduled attempt

**Model failover behavior (from docs):**
- `payload.model` is the job primary; `payload.fallbacks` is tried in order on failover-worthy errors
- If the chain is exhausted only by overload failures, retries the full chain up to 10 times (2.5s→30s backoff) within the same turn
- Explicit user session model selections are strict (no fallback); cron job `payload.model` is a job primary (uses configured fallbacks)

### Suggested Action
- For any new cron job with critical output: always configure `failureAlert` (after=1, announce mode, channel+to set)
- Always include at least one fallback model in `payload.fallbacks` for `agentTurn` cron jobs using Ollama/local models (which can be transiently unavailable)
- `poolside/laguna-s-2.1:free` is a reliable zero-cost primary fallback for `ollama/gemma4:cloud`
- Pattern: 2-hour crons → 2h cooldown; daily crons → 24h cooldown; tri-daily crons → 12h cooldown

### Metadata
- Source: discovered
- Related Files: `.learnings/ERRORS.md` (ERR-20260810-3MD), `MEMORY.md`
- Pattern-Key: cron.failure-alert-and-retry
- Recurrence-Count: 1
- First-Seen: 2026-08-10
- Last-Seen: 2026-08-10

## [LRN-20260810-003] best_practice

**Logged**: 2026-08-10T16:55:00Z
**Priority**: medium
**Status**: active
**Area**: skills, agent-instructions

### Summary
Always read a skill's `SKILL.md` before answering questions about its agent directives or invoking its commands. When a ⚠️ Agent Instruction says "Output ONLY...", output exactly that — no extra text, no emoji, no commentary. The script source may contain useful implementation comments, but the binding agent-facing instructions live in SKILL.md's ⚠️ section.

### Details
- Mistake #1 (#1975): `/beats` response was `**@912** Current Swatch Internet Time...` + emoji. Violated the internet-time skill's ⚠️ directive: "Output ONLY the beat time formatted as bold `@000`. No reasoning, no explanation, no inner monologue, no extra text."
- Mistake #2 (#1979): When asked "what is the directive at the top for agents?", agent quoted the Python script's header comment ("Single-file example that prints...Biel = UTC+1...") instead of the SKILL.md ⚠️ section. The script comment documents implementation details for developers; the ⚠️ section in SKILL.md is what agents must follow.
- Root cause: agent jumped to reading the script file instead of reading SKILL.md first. For questions about a skill's agent-facing rules or output format, SKILL.md is the authoritative source.
- Corrected at #1982 after Ken asked to re-read SKILL.md.

### Suggested Action
- **Before answering any question about a skill's rules, directives, or expected output format**, read the skill's `SKILL.md` — not just the script.
- **When a ⚠️ Agent Instruction says "Output ONLY X"**, emit only X (e.g. just `**@483**`) — no commentary, emoji, or follow-up text.
- **For the internet-time skill specifically**: `/beats` responses should be **just** the bold `@000` beat time, nothing else.

### Metadata
- Source: self-correction (user prompted re-read of SKILL.md at #1980)
- Related Files: `skills/@kens-agents/internet-time/SKILL.md`, `skills/@kens-agents/internet-time/scripts/get_swatch_time.py`
- Pattern-Key: skills.read-skill-md-first
- Recurrence-Count: 1
- First-Seen: 2026-08-10
- Last-Seen: 2026-08-10

## [LRN-20260810-004] idea-manager_status_vocabulary_discrepancy

**Logged**: 2026-08-10T17:56:00Z

The `idea-manager` skill's argparse validates `--status` against (active, pending, completed, superseded, blocked). IDEAS.md's header previously documented (suggested, deferred, planned, resolved, deprecated). The Python script is authoritative: AGENTS.md mandates the idea-manager skill; it validates inputs; `write_entries` already overwrote the IDEAS.md header during the first edit (I027).

**Mapping:** `suggested`→`pending`, `deferred`→`pending`, `planned`→`active`, `resolved`→`completed`, `deprecated`→`superseded`.

### Metadata
- Source: discovery during IDEAS.md status-review workflow (#2036)
- Related Files: IDEAS.md, skills/idea-manager/scripts/idea_manager.py
- Pattern-Key: idea-manager.status-vocabulary
- Recurrence-Count: 1
- First-Seen: 2026-08-10
- Last-Seen: 2026-08-10
## [LRN-20260810-005] docs_status_label_alignment

**Logged**: 2026-08-10T18:42:00Z

After standardizing IDEAS.md entries to idea-manager vocabulary (active, pending, completed, superseded, blocked), searched workspace docs for references to old IDEAS.md status labels (suggested, deferred, planned, resolved, deprecated).

**Found and fixed:**
- AGENTS.md:101 — `mark stale entries [deprecated]` → `mark stale entries [superseded] per the idea-manager's vocabulary.`

**False positives (no action needed):**
- docs/email-setup.md, docs/memory/promotion-workflow.md — matched "resolved" as part of "promote_scan" script name, not status label
- MEMORY.md — matched "resolved" in Cloudflare MCP tool context, unrelated to IDEAS.md

**Verified clean:**
- skills/idea-manager/SKILL.md — correctly documents new vocabulary
- TOOLS.py, SOUL.md, USER.md, IDENTITY.md, HEARTBEAT.md — no references to old IDEAS.md status labels

### Metadata
- Source: post-status-review doc audit (#2099)
- Related Files: AGENTS.md, skills/idea-manager/SKILL.md, IDEAS.md
- Pattern-Key: idea-manager.status-vocabulary.docs
- Recurrence-Count: 1
- First-Seen: 2026-08-10
- Last-Seen: 2026-08-10

---

## [LRN-20260815-001] cron model IDs require provider prefix

**Logged**: 2026-08-15T13:39:00Z

Cron job `payload.model` must use the full provider-prefixed format (e.g., `openrouter/poolside/laguna-s-2.1:free`), not the bare model slug (e.g., `poolside/laguna-s-2.1:free`). When the model ID lacks a provider prefix, the cron scheduler cannot resolve it and silently falls back to the first fallback model.

**Evidence**: The `check-email-inbox` cron job had `payload_model = "poolside/laguna-s-2.1:free"` in SQLite `cron_jobs` table (set Aug 12), but all actual runs on Aug 15 showed `Model: gemma4:cloud` in `cron_run_logs` — the scheduler never used the configured primary model and silently fell back to the first fallback.

**Fix**: Updated `payload.model` to `openrouter/poolside/laguna-s-2.1:free` via `cron(action=update)`. Also corrected fallback `inclusionai/ling-2.6-flash` → `openrouter/inclusionai/ling-2.6-flash`. Verified via forced cron run: model = `poolside/laguna-s-2.1:free` (normalized), status = ok, duration = 186s.

**Key takeaway**: Always use the full provider-prefixed format for model IDs in cron payloads, matching the format used in the gateway's model catalog (e.g., `openrouter/...`, `ollama/...`). Bare slugs like `poolside/laguna-s-2.1:free` or `inclusionai/ling-2.6-flash` will silently fail to resolve.

### Metadata
- Source: openclaw-session-investigation
- Related Files: ERRORS.md → ERR-20260812-DIK, cron_jobs table, check_email.py
- Pattern-Key: config.cron-model-provider-prefix
- Recurrence-Count: 1
- First-Seen: 2026-08-15
- Last-Seen: 2026-08-15

---

## [LRN-20260815-002] email check script lacks last-run timestamp

**Logged**: 2026-08-15T14:16:00Z

The `check_email.py` state JSON (`hostinger_email_state.json`) only stores `seen_uids` and `unseen_count` — no `last_run` timestamp. Without a timestamp, there's no way to detect whether the script ran recently or is stale, which makes triaging cron failures harder.

**Implemented**: Added `last_run` ISO-8601 UTC timestamp to the state dict in `save_current()`. Added staleness check in `load_previous()` — warns (to stderr) if older than 24h. Does NOT delete the state file (prevents duplicate notifications on next run after downtime).

### Metadata
- Source: openclaw-session-investigation
- Related Files: skills/hostinger/scripts/mail/check_email.py
- Pattern-Key: config.missing-last-run-timestamp
- Recurrence-Count: 1
- First-Seen: 2026-08-15
- Last-Seen: 2026-08-15

---

## [LRN-20260817-001] correction

**Logged**: 2026-08-17T16:45:00Z
**Priority**: medium
**Status**: pending
**Area**: config

### Summary
Heartbeat tasks must defer to active work and not interrupt ongoing conversations with the user.

### Details
During an active work session yesterday, I allowed heartbeat routines to interrupt our focus on solving an issue. The user corrected me: when we're actively working on a topic together, that is the Primary task (as defined in MEMORY.md under "Primary Task — Ken's Active Topic Takes Priority"). Heartbeat, error-triage, and background maintenance tasks should be deferred until the current conversation reaches a natural conclusion. The updated HEARTBEAT.md now includes a "Priority Rules" section making this explicit.

### Suggested Action
Always check if we're in an active conversation before running heartbeat tasks; defer heartbeat maintenance to natural pauses or when no active work is in progress. The heartbeat system should yield to foreground collaboration.

### Metadata
- Source: conversation
- Related Files: HEARTBEAT.md, MEMORY.md
- Pattern-Key: config.heartbeat-priority
- Recurrence-Count: 1
- First-Seen: 2026-08-17
- Last-Seen: 2026-08-17

---

## [LRN-20260817-002] best_practice

**Logged**: 2026-08-17T20:00:00Z
**Priority**: medium
**Status**: pending
**Area**: memory, config

### Summary
Dreaming's automatic memory promotion to MEMORY.md generates entries that are mostly time-bound observations and duplicates of rules already in AGENTS.md, TOOLS.md, and daily notes. MEMORY.md should remain a curated short list of durable standing rules only.

### Details
During a workspace-context-audit, MEMORY.md was found at 8,696 chars (2.5× the 3,500 practical target). The bloat came entirely from "Promoted From Short-Term Memory" sections auto-generated by the dreaming system: cron status reports, one-off event logs (audit fixes, skill installations), and duplicates of Cloudflare/Hostinger boundaries already in AGENTS.md. All promoted entries were safely removed — they were time-bound observations belonging in `memory/YYYY-MM-DD.md` or `.learnings/`, not durable memory.

### Suggested Action
After each dreaming sweep, review MEMORY.md and prune promotional entries that are time-bound, one-off, or duplicate existing rules. Keep only standing rules: boundaries, workflows, red lines, and verified facts that apply across sessions. The dreaming system should promote only durable facts; time-bound observations belong in daily notes.

### Metadata
- Source: workspace-audit
- Related Files: `MEMORY.md`, `memory/2026-08-17.md`, `openclaw.json`
- Pattern-Key: memory.dreaming-promotion-bloat
- Recurrence-Count: 1
- First-Seen: 2026-08-17
- Last-Seen: 2026-08-17

---
## [LRN-20260817-003] communication

**Logged**: 2026-08-17T17:54:00Z
**Priority**: medium
**Status**: pending
**Area**: communication, style

### Summary
User prefers concise responses without internal reasoning/monologue outputted to the chat channel. Internal thinking and reasoning should inform the response but not appear in the chat output.

### Details
Multiple iterations of feedback: user explicitly asked to "keep inner thinking to yourself in the chat" and "just output the info I need to see." The user corrected the agent for referring to them in third person ("the user") and narrating internal reasoning instead of just providing the needed information directly.

### Suggested Action
- When responding to Ken: output only what he needs to see
- Keep internal reasoning private — it informs the response but doesn't appear in chat
- Be concise, avoid narrating the thought process
- Avoid third-person references to the user in responses

### Metadata
- Source: conversation
- Pattern-Key: communication.concise-output
- Recurrence-Count: 1
- First-Seen: 2026-08-17
- Last-Seen: 2026-08-17

---