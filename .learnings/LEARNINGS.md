
## [LRN-20260729-002] best_practice

**Logged**: 2026-07-29T15:02:00Z
**Priority**: medium
**Status**: pending
**Area**: clawhub, skills, packaging

### Summary
`clawhub uninstall` does not remove skills installed from a local path via `openclaw skills install <path>`.

### Details
Skills installed from a local path are listed as "Manually installed (not tracked by clawhub)" when running `clawhub list`. Running `clawhub uninstall <slug>` returns "Not installed". To refresh a locally installed skill, manually remove its directory from `~/.openclaw/workspace/skills/<slug>` and then reinstall with `openclaw skills install <path> --as <slug>`.

### Suggested Action
- For ClawHub-tracked skills: use `clawhub uninstall <slug>`
- For manually installed skills: `rm -rf ~/.openclaw/workspace/skills/<slug>` then `openclaw skills install <path> --as <slug>`

### Metadata
- Source: discovered
- Related Files: `TOOLS.md`
- Pattern-Key: clawhub.uninstall-local-skills
- Recurrence-Count: 1
- First-Seen: 2026-07-29
- Last-Seen: 2026-07-29

---

## [LRN-20260729-003] best_practice

**Logged**: 2026-07-29T15:02:00Z
**Priority**: medium
**Status**: pending
**Area**: clawhub, skills, packaging

### Summary
ClawHub's `clawhub publish` only includes specific file types; root-level `.json` files are excluded.

### Details
When publishing a skill, ClawHub includes `SKILL.md`, `README.md`, `scripts/*.py`, and `scripts/*.json`, but excludes root-level non-markdown files, `*.sh`, `*.yaml`, `*.yml`, and Dockerfiles. Our documentation skills originally stored reference JSON files at the root, which would have been silently dropped during publish. The fix was to move JSON data into `scripts/` and update `SKILL.md` to reference `scripts/<name>.json`.

### Suggested Action
- Place JSON reference data in `scripts/` if it must be bundled with the skill
- Or embed small config/docs directly in `SKILL.md` inside `<details>` blocks
- Avoid relying on root-level non-md files in published skills

### Metadata
- Source: discovered
- Related Files: `clawhub-publish-conventions` skill
- Pattern-Key: clawhub.file-inclusion-rules
- Recurrence-Count: 1
- First-Seen: 2026-07-29
- Last-Seen: 2026-07-29

---

## [LRN-20260729-005] best_practice

**Logged**: 2026-07-29T15:55:00Z
**Priority**: medium
**Status**: pending
**Area**: clawhub, skills, publishing

### Summary
ClawHub skills are not immediately visible after publish — they go through moderation/approval first.

### Details
After successfully publishing `bootstrap-docs-v5-3-8@1.0.0` and `preact-docs-v10-29-7@1.0.0` via `clawhub skill publish`, the skills did not appear on ClawHub immediately. Visiting `https://clawhub.ai/s/kens-agents/bootstrap-docs-v5-3-8` redirected to a "We couldn't find that page" message. Earlier test publishes showed status `pending.publication` under moderation. Published skills must be approved by a moderator before they are publicly listed.

### Suggested Action
- After publishing, wait for moderator approval before expecting the skill to be installable or visible on the site
- Do not attempt to install from ClawHub until approval is confirmed
- Check `clawhub inspect <slug>` or the ClawHub dashboard for status updates

### Metadata
- Source: user_correction
- Related Files: `MEMORY.md`
- Pattern-Key: clawhub.publish-moderation-queue
- Recurrence-Count: 1
- First-Seen: 2026-07-29
- Last-Seen: 2026-07-29

---

## [LRN-20260729-006] best_practice

**Logged**: 2026-07-29T15:45:00Z
**Priority**: medium
**Status**: pending
**Area**: clawhub, skills, publishing

### Summary
ClawHub CLI `clawhub skill publish` requires an absolute path to the skill folder; relative paths fail with "SKILL.md required".

### Details
When running `clawhub skill publish . --dry-run` from inside the skill directory, the CLI returned `Error: SKILL.md required` even though `SKILL.md` existed. The same command with the full absolute path succeeded: `clawhub skill publish /home/ken/Agents/doc-skills/generated-skills/bootstrap-docs-v5.3.8 --dry-run` printed `Would publish bootstrap-docs-v5-3-8@1.0.0`.

### Suggested Action
- Always use the absolute path when running `clawhub skill publish` or `clawhub publish`
- Do not rely on relative paths or `cd` into the skill directory before publishing

### Metadata
- Source: discovered
- Related Files: `clawhub-publish-conventions` skill, `clawhub-publish-mother-skill` skill
- Pattern-Key: clawhub.publish-absolute-path
- Recurrence-Count: 1
- First-Seen: 2026-07-29
- Last-Seen: 2026-07-29

---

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





## [LRN-20260724-007] best_practice

**Logged**: 2026-07-24T19:09:00Z
**Priority**: medium
**Status**: pending
**Area**: config

### Summary
Hostinger Mail API doesn't expose signature or identity endpoints — outgoing signatures must be handled client-side

### Details
The Hostinger Web UI lets you configure a per-mailbox signature, but the REST API has no signature/identity endpoints. The V1SendRequest schema has no `signature_identity_id` field. Signatures configured in the Web UI are NOT appended to API-sent messages (confirmed by testing — 3 outgoing messages had no signature).

The fix: create a `signature.txt` file in the script directory and auto-append it to outgoing message bodies in the CLI wrapper. Use `---` separator for text, styled `<p>` block for HTML. Provide `--no-signature` flag for machine-to-machine sends (webhooks, etc.) but make signature mandatory for human recipients.

### Suggested Action
Always append signature.txt to outgoing API emails. The signature gives humans a contact path (help@kendawson.online) instead of trying to communicate with the agent. This is a hard rule documented in MEMORY.md.

### Metadata
- Source: user_feedback
- Related Files: `scripts/email-api/signature.txt`, `scripts/email-api/hostinger_mail.py`, `MEMORY.md`
- Pattern-Key: api.missing-endpoint
- Recurrence-Count: 1
- First-Seen: 2026-07-24
- Last-Seen: 2026-07-24

---


## [LRN-20260724-010] insight

**Logged**: 2026-07-24T20:30:00Z
**Priority**: low
**Status**: pending
**Area**: infra

### Summary
Consolidate all vendor tooling under one scripts/ folder for clarity and disaster recovery

### Details
Moved `scripts/email-api/` → `scripts/hostinger/email-api/` and renamed old `scripts/hostinger/` → `scripts/old-mcp-code/`. This puts all Hostinger tools (official MCP server config + Agentic Mail CLI) under one folder with a consolidated README covering architecture, disaster recovery, token separation, and API reference.

The disaster recovery section in the README lists exact reinstall commands (npm-global packages, Python venv, MCP reload). A `scripts/backup/packages.txt` file tracks installed npm-global package versions as a reference (not backed up to USB, but the workspace backup includes it).

### Suggested Action
When a vendor has multiple tools (MCP server + CLI wrapper + API specs), consolidate them under `scripts/<vendor>/` with a top-level README. Keep deprecated code in a clearly named archive folder (`old-mcp-code/`) until the user decides to delete it.

### Metadata
- Source: conversation
- Related Files: `scripts/hostinger/README.md`, `scripts/backup/packages.txt`
- Pattern-Key: config.folder-consolidation
- Recurrence-Count: 1
- First-Seen: 2026-07-24
- Last-Seen: 2026-07-24

---








## [LRN-20260727-003] knowledge_gap

**Logged**: 2026-07-27T10:15:00Z
**Priority**: medium
**Status**: pending
**Area**: api

### Summary
Nextcloud version differences can cause API behavior changes — don't assume third-party skill bugs are developer errors

### Details
The `openclaw-nextcloud` skill's Deck DELETE operations returned 403 Forbidden on our Nextcloud 34.0.2 instance. Initial assumption was that the developer had a bug (using `this._headers` without Content-Type for DELETEs). But Ken pointed out: the developer likely runs a different Nextcloud version where DELETE without Content-Type works fine. If the developer were hitting 403 errors, they'd notice and fix it.

Nextcloud 34.0.2 appears to have tightened its API requirements, now requiring `Content-Type: application/json` on DELETE requests. Older versions may not enforce this. This means the "bug" is version-specific, not a developer oversight.

### Suggested Action
When a third-party tool fails against our infrastructure:
1. Consider version differences before assuming developer bugs
2. Check our server version (currently Nextcloud 34.0.2) against the tool's tested version
3. Document the version-specific behavior in SKILL_MODIFICATIONS.md
4. Don't file GitHub issues assuming bugs until confirming the version context

### Metadata
- Source: user_correction
- Related Files: `skills/openclaw-nextcloud/SKILL_MODIFICATIONS.md`
- Pattern-Key: api.version-behavior-difference
- Recurrence-Count: 1
- First-Seen: 2026-07-27
- Last-Seen: 2026-07-27

---


## [LRN-20260727-005] best_practice

**Logged**: 2026-07-27T16:30:00Z
**Priority**: medium
**Status**: pending
**Area**: tools

### Summary
Custom skills that handle multi-line CLI input should reference the `format` tool in their gotcha tables and command examples

### Details
When updating the deck-date-sync skill, found it still referenced `$(cat /tmp/file)` for passing multi-line descriptions to the Nextcloud CLI. The workspace now has a dedicated `format` tool (`/usr/local/bin/format`) that escapes shell-quoting gotchas ($, backticks, backslashes) for safe use inside `"$(...)"` substitution.

Updated the skill's gotcha table and command examples to use `$(format /tmp/desc.md)` instead of `$(cat /tmp/file)`. Any skill or workflow that passes multi-line content as CLI arguments should follow the same pattern.

### Suggested Action
When creating or updating skills that handle multi-line CLI input:
1. Use `$(format /tmp/desc.md)` instead of `$(cat /tmp/file)`
2. Double quotes around the substitution are REQUIRED
3. Reference `docs/format-tool.md` for details
4. Add this to the skill's gotcha table

### Metadata
- Source: conversation
- Related Files: skills/deck-date-sync/SKILL.md, docs/format-tool.md
- Pattern-Key: skill.format-tool-reference
- See Also: LRN-20260727-002
- Recurrence-Count: 1
- First-Seen: 2026-07-27
- Last-Seen: 2026-07-27

---




## [LRN-20260729-002] best_practice

**Logged**: 2026-07-29T02:45:00Z
**Priority**: medium
**Status**: pending
**Area**: frontend

### Summary
Iterative Preact SPA development should commit frequently to the agent fork (`kens-agents`) and only open upstream PRs for production-ready code.

### Details
The user clarified the workflow: work locally in `~/Agents`, back up to `github.com/kens-agents`, and only open PRs to `kendawson-online` when the code is finished and production-bound. This avoids noisy PRs during active iteration.

### Suggested Action
When the user says "check code into your personal Github" or similar, push to the `kens-agents` fork on `main`. Reserve PRs for explicit production handoff.

### Metadata
- Source: user_feedback
- Related Files: ~/Agents/pushupman
- Tags: git, workflow, github
- Pattern-Key: vcs.fork-vs-pr-workflow
- Recurrence-Count: 1
- First-Seen: 2026-07-28
- Last-Seen: 2026-07-28

---

## [LRN-20260729-003] best_practice

**Logged**: 2026-07-29T02:45:00Z
**Priority**: medium
**Status**: pending
**Area**: frontend

### Summary
Vite dev server can listen on all interfaces to allow LAN/mobile testing.

### Details
To test the Preact app on a tablet on the same network, I configured `vite.config.js` with `host: '0.0.0.0'` and started the dev server with `npm run dev -- --host 0.0.0.0`. The tablet could then access the app via the host's LAN IP.

### Suggested Action
When the user asks to test on another device, set `host: '0.0.0.0'` in `vite.config.js` and restart the dev server with `--host 0.0.0.0`.

### Metadata
- Source: conversation
- Related Files: ~/Agents/pushupman/vite.config.js
- Tags: vite, dev-server, testing, networking
- Pattern-Key: dev.lan-mobile-testing
- Recurrence-Count: 1
- First-Seen: 2026-07-28
- Last-Seen: 2026-07-28

---

## [LRN-20260729-004] best_practice

**Logged**: 2026-07-29T02:45:00Z
**Priority**: medium
**Status**: pending
**Area**: frontend

### Summary
When restructuring a Preact/React app, prefer rewriting the whole component file rather than complex multi-block edits to avoid indentation and mismatched tag errors.

### Details
During round 2 changes, an `edit` call on `Dashboard.jsx` left mismatched closing tags because multiple overlapping structural edits were made. Rewriting the entire component file was cleaner and avoided hidden JSX syntax errors.

### Suggested Action
For structural component refactors (reordering DOM, swapping column order, etc.), write the whole file instead of chained `edit` calls.

### Metadata
- Source: error
- Related Files: ~/Agents/pushupman/src/pages/Dashboard.jsx
- Tags: preact, react, jsx, refactoring
- Pattern-Key: frontend.jsx-structural-edit
- Recurrence-Count: 1
- First-Seen: 2026-07-28
- Last-Seen: 2026-07-28

---

---

## [LRN-20260730-001] best_practice

**Logged**: 2026-07-30T00:22:00Z
**Priority**: medium
**Status**: pending
**Area**: soul, identity, verification

### Summary
SOUL.md contains personal traits (favorite color: blue, favorite animal: lobster) that serve as read-verification checkpoints. Ken uses these to confirm the agent has read SOUL.md at session start.

### Details
When Ken starts a new session or switches models, he may ask "What is your favorite color?" or "What is your favorite animal?" to verify the agent has loaded SOUL.md. The correct answers are: color = blue, animal = lobster. These are not arbitrary preferences — they are intentional identity markers.

### Suggested Action
- Always read SOUL.md at session start (per BOOT.md).
- When asked "What is your favorite color?" find the answer in SOUL.md.
- When asked "What is your favorite animal?" find the answer in SOUL.md.
- Do not confuse Bert's preferences with Ken's preferences (Ken's favorite color is red).

### Metadata
- Source: user_instruction
- Related Files: `SOUL.md`, `USER.md`
- Pattern-Key: soul.identity-verification
- Recurrence-Count: 1
- First-Seen: 2026-07-30
- Last-Seen: 2026-07-30
