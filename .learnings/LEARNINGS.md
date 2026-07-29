## [LRN-20260729-001] best_practice

**Logged**: 2026-07-29T15:02:00Z
**Priority**: high
**Status**: pending
**Area**: clawhub, skills, publishing

### Summary
Never publish skills to ClawHub without explicit user approval after 100% testing.

### Details
During local testing of documentation skills, the agent mistakenly published two test versions to ClawHub (`bootstrap-v5-3-8-test` and `preact-v10-29-7-test`) instead of installing them locally. This violated the user's explicit instruction to not publish until told to. The test skills were hidden by moderation (`pending.publication`) and could not be deleted by the owner.

### Suggested Action
- For testing: use `openclaw skills install <local-path>`
- For publishing: wait for explicit user approval after full validation
- Promoted to `MEMORY.md` under General Safety as a standing rule

### Metadata
- Source: user_correction
- Related Files: `MEMORY.md`
- Pattern-Key: clawhub.publish-requires-approval
- Recurrence-Count: 1
- First-Seen: 2026-07-29
- Last-Seen: 2026-07-29

---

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

## [LRN-20260724-004] best_practice

**Logged**: 2026-07-24T19:09:00Z
**Priority**: high
**Status**: pending
**Area**: backend

### Summary
When building a CLI wrapper against an unfamiliar SDK, use a diagnostic script to discover actual field names before assuming

### Details
Building the Hostinger Mail API CLI wrapper, every field name assumption was wrong:
- Expected `account_id` → actual `order_resource_id`
- Expected `messages_count` → actual `message_count`
- Expected `from_` → actual `from` (a V1FolderMessagesMessageAddress object, not a string)
- Expected `body` → actual `text`/`html` (two separate fields)
- Expected `html` as bool → actual `html` as Optional[str]
- Expected `in_reply_to` as string → actual V1SendMessageRef(uid, folder) object
- Expected `send_email` on MessagesApi → actual SendApi (separate class)

Each wrong assumption caused an AttributeError or TypeError at runtime. Writing test_api.py first to print raw fields and object types would have saved 6+ rounds of trial-and-error.

### Suggested Action
When building against an unfamiliar SDK/API:
1. Write a diagnostic script first that prints `type(obj)` and `list(obj.__dict__.keys())` for each response object
2. Only then build the CLI wrapper with correct field names
3. Keep the diagnostic script for future SDK version changes
4. Also check the OpenAPI spec JSON file for schema definitions if available

### Metadata
- Source: error
- Related Files: `scripts/email-api/test_api.py`, `scripts/email-api/hostinger_mail.py`, `scripts/email-api/hostinger-mail-api.json`
- Pattern-Key: api.schema-mismatch
- See Also: ERR-20260724-003
- Recurrence-Count: 6
- First-Seen: 2026-07-24
- Last-Seen: 2026-07-24

---

## [LRN-20260724-005] best_practice

**Logged**: 2026-07-24T19:09:00Z
**Priority**: medium
**Status**: promoted
**Area**: backend

### Summary
Hostinger Mail SDK response objects contain non-JSON-serializable types — always sanitize before json.dumps()

### Details
The Hostinger Mail SDK returns pydantic objects with:
- V1FolderMessagesMessageAddress objects (from/to fields) — need .to_dict() or manual extraction
- datetime objects — need .isoformat() conversion
- Lists of nested objects — need iteration + conversion

Direct `json.dumps(msg.data.to_dict())` fails because pydantic's to_dict() preserves datetime objects. Need a sanitize() function that recursively converts datetimes, nested pydantic objects, and lists.

### Suggested Action
Use a sanitize() helper for all SDK response serialization:
```python
def sanitize(obj):
    if isinstance(obj, dict): return {k: sanitize(v) for k, v in obj.items()}
    elif isinstance(obj, list): return [sanitize(v) for v in obj]
    elif hasattr(obj, "isoformat"): return obj.isoformat()  # datetime
    elif hasattr(obj, "to_dict"): return sanitize(obj.to_dict())  # pydantic
    else: return obj
```

**Promoted**: TOOLS.md (Hostinger Mail API section)

### Metadata
- Source: error
- Related Files: `scripts/email-api/hostinger_mail.py`
- Pattern-Key: runtime.json-serialization
- See Also: ERR-20260724-003
- Recurrence-Count: 3
- First-Seen: 2026-07-24
- Last-Seen: 2026-07-24

---

## [LRN-20260724-006] insight

**Logged**: 2026-07-24T19:09:00Z
**Priority**: medium
**Status**: promoted
**Area**: config

### Summary
Edit tool mangles triple-quote Python docstrings — always verify syntax after edits

### Details
The `edit` tool occasionally drops one quote from triple-quoted docstrings (`"""` → `""`). This causes `SyntaxError: unterminated triple-quoted string literal` that's hard to spot visually in the diff. Happened twice during the email API build session.

The fix is to always run a syntax check after editing Python files:
```bash
python3 -c "import ast; ast.parse(open('file').read())"
```

**Promoted**: TOOLS.md (added as general pattern note)

### Metadata
- Source: error
- Related Files: `scripts/email-api/hostinger_mail.py`
- Pattern-Key: runtime.docstring-corruption
- See Also: ERR-20260724-004
- Recurrence-Count: 2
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
## [LRN-20260724-008] knowledge_gap

**Logged**: 2026-07-24T20:30:00Z
**Priority**: high
**Status**: promoted
**Area**: config

### Summary
Hostinger API has three separate layers — General, Mail Provisioning, and Agentic Mail — each with different SDKs, specs, and MCP servers

### Details
The Hostinger API is not one monolithic thing. It has three distinct layers:

1. **General API** (domains, DNS, hosting, VPS, billing, ecommerce) — OpenAPI spec at https://developers.hostinger.com, SDK via `hostinger/api-python-sdk`, MCP via `hostinger-api-mcp` npm package (268 tools, stdio transport)
2. **Mail Provisioning** (mailbox CRUD, tokens, forwarders, autoreplies, webhooks) — included in the General API spec and MCP server (31 tools like `mail_listMailboxesV1`, `mail_listAPITokensV1`)
3. **Agentic Mail** (message read/send/search/move/delete/flags) — SEPARATE API at https://api.mail.hostinger.com, SEPARATE OpenAPI spec (hostinger-mail-api.json, 18 endpoints), SEPARATE SDK (`hostinger-mail-api` pip package), SEPARATE MCP server (remote HTTP at `mcp.mail.hostinger.com/mcp`)

The General API OpenAPI spec (v1.8.0) has ZERO mail endpoints — Agentic Mail is entirely separate. This caused confusion when we assumed the MCP server's `mail_*` tools covered day-to-day email. They do NOT — those are provisioning tools only. Day-to-day email operations (read, send, search, move, delete, flags) use the Agentic Mail API, which requires its own token (scoped to a specific mailbox, not full-access).

### Suggested Action
Always clarify which "Hostinger Mail" layer you're talking about. The MCP server's `mail_*` tools = admin/provisioning. The CLI wrapper at `scripts/hostinger/email-api/` = day-to-day messaging. Never confuse `hostinger-api-token` (full-access) with `hostinger-api-token-email` (mailbox-scoped).

### Metadata
- Source: conversation
- Related Files: `scripts/hostinger/README.md`, `TOOLS.md`
- Pattern-Key: api.architecture-mismatch
- Recurrence-Count: 1
- First-Seen: 2026-07-24
- Last-Seen: 2026-07-24
- **Promoted**: TOOLS.md, scripts/hostinger/README.md

---

## [LRN-20260724-009] best_practice

**Logged**: 2026-07-24T20:30:00Z
**Priority**: medium
**Status**: promoted
**Area**: config

### Summary
Official Hostinger MCP server (`hostinger-api-mcp`) replaces custom hand-rolled MCP server with zero maintenance burden

### Details
Hostinger publishes an official MCP server as an npm package (`hostinger-api-mcp`). It covers the full General API (268 tools) via stdio transport, requires only Node.js 24+ and an API token env var. Our previous custom MCP server had 3 read-only domain tools and required custom Node.js code with Cloudflare User-Agent workaround.

Migration was simple: `npm install -g hostinger-api-mcp --prefix ~/.npm-global`, wire into OpenClaw via `openclaw mcp add hostinger-api ... --transport stdio`, remove old registration. The official server handles auth (token or OAuth), Cloudflare, and all API quirks internally.

Key considerations:
- 268 tools is too many for agent context window — use `openclaw mcp tools --include` filter to expose only needed categories
- Tool names auto-truncated to fit provider-safe length (e.g. `agency-hosting_changeAgencyPlanWebsiteWordPressCo` instead of full `...WordPressCoreVersionV1`)
- Scoped binaries available (`hostinger-domains-mcp`, `hostinger-dns-mcp`, etc.) if you want lighter per-category servers
- The old custom server code archived at `scripts/old-mcp-code/` — kept for reference only, never re-register

### Suggested Action
Prefer official vendor MCP servers over hand-rolled ones when available. Less maintenance, better coverage, handles edge cases (like Cloudflare) internally. Archive custom code but keep it for reference in case the official server drops a feature you relied on.

### Metadata
- Source: conversation
- Related Files: `scripts/hostinger/README.md`, `scripts/old-mcp-code/`, `TOOLS.md`
- Pattern-Key: deps.official-over-custom
- Recurrence-Count: 1
- First-Seen: 2026-07-24
- Last-Seen: 2026-07-24
- **Promoted**: TOOLS.md, scripts/hostinger/README.md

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
## [LRN-20260724-011] correction

**Logged**: 2026-07-24T20:56:00Z
**Priority**: high
**Status**: resolved
**Area**: config

### Summary
OpenClaw memory_search now uses a LOCAL embedding model — no external API key needed (original entry said OpenAI key was required, which was wrong for current setup)

### Details
The `memory_search` tool returned an error saying the index metadata is missing and suggested running `openclaw memory index --force`. But memory indexing requires an OpenAI embedding API key, which we don't have. We should never follow that suggestion.

Our actual memory system is file-based:
1. `MEMORY.md` — long-term standing rules and facts (curated wisdom)
2. `memory/*.md` — daily notes (raw logs, short-term)
3. `.learnings/` — self-improving agent skill logs (errors, learnings, feature requests)
4. `scripts/memory/promote_scan.py` — cron that scans daily notes for durable-fact candidates to promote to MEMORY.md

When memory_search fails, read the files directly with `read` / `grep` instead of trying to rebuild the index.

### Suggested Action
Add this to TOOLS.md as a gotcha. Never run `openclaw memory index --force`. Use file reads when semantic search is unavailable.

### Metadata
- Source: user_feedback
- Related Files: `MEMORY.md`, `TOOLS.md`, `memory/*.md`
- Pattern-Key: config.missing-api-key
- Recurrence-Count: 1
- First-Seen: 2026-07-24
- Last-Seen: 2026-07-24

### Resolution
- **Resolved**: 2026-07-27T16:30:00Z
- **Notes**: OpenClaw now uses local embedding model (nomic-embed-text-v1.5.Q5_K_M.gguf via node-llama-cpp). Index rebuilt 2026-07-26. No external API key required. `openclaw memory status --index --agent main` is now a valid diagnostic command.
- **See Also**: LRN-20260727-006

---
## [LRN-20260724-012] best_practice

**Logged**: 2026-07-24T23:06:00Z
**Priority**: high
**Status**: pending
**Area**: tools

### Summary
For files with multiple scattered changes, use `edit` tool instead of `apply_patch` — `edit` matches on unique text blocks, not exact line numbers

### Details
The `apply_patch` tool requires exact context line matching in its hunks. Even a single character difference (extra space, different wording, line number drift) causes the entire patch to fail. This makes it fragile for:
- Files that may have been modified since the patch was generated
- Changes spread across multiple non-contiguous sections
- Patches created from memory or summary rather than fresh `git diff`

The `edit` tool is more robust because:
- Matches on unique `oldText` patterns rather than line numbers
- Each replacement is independent (no cascading failures)
- Easier to verify that `oldText` exactly matches current file content
- Can target multiple scattered changes in a single call with multiple `edits[]` entries

### Suggested Action
**Use `apply_patch` when**:
- Changes are contiguous (single code block)
- You have a clean `git diff` from the exact current file state
- The file hasn't been modified since patch generation

**Use `edit` when**:
- Changes are scattered across multiple sections
- File may have drifted since patch was created
- You need to make multiple small changes to different parts of a file
- Context lines are uncertain or hard to match exactly

### Metadata
- Source: error
- Related Files: `README.md`, `TOOLS.md`
- Pattern-Key: tool.edit-vs-patch
- Recurrence-Count: 1
- First-Seen: 2026-07-24
- Last-Seen: 2026-07-24

---

## [LRN-20260725-001] best_practice

**Logged**: 2026-07-25T18:00:00Z
**Priority**: high
**Status**: pending
**Area**: deps

### Summary
npm audit fix --force can introduce SemVer-major breaking changes that silently break builds

### Details
Running `npm audit fix --force` upgraded two packages to new major versions:
- @rollup/plugin-terser → 1.0.0 (no breaking changes, just worked)
- rollup-plugin-copy → 2.0.1 (completely changed the targets config API, broke the build)

The `--force` flag allows npm to upgrade across SemVer major boundaries, which by definition can include breaking API changes. The build broke silently (rollup-plugin-copy v2 requires a different config format). Only running `npm run build` after the audit revealed the breakage.

### Suggested Action
After running `npm audit fix --force`:
1. Check the output for any "SemVer major" upgrade notices
2. Immediately run `npm run build` and `npm test`
3. Read the changelog/migration docs for any major-version packages
4. If a breaking change is found, update config files before committing

### Metadata
- Source: error
- Related Files: `rollup.config.js`, `package.json`
- Pattern-Key: deps.major-version-break
- See Also: ERR-20260725-001
- Recurrence-Count: 1
- First-Seen: 2026-07-25
- Last-Seen: 2026-07-25

---

## [LRN-20260725-002] best_practice

**Logged**: 2026-07-25T18:00:00Z
**Priority**: high
**Status**: pending
**Area**: config

### Summary
Before deleting any file, search ALL config files for aliases or references to it

### Details
Deleted `src/mocks/swiper-mock.js` thinking it was unused because the actual mock was inline in `tests/setup.js`. But `vitest.config.js` had a resolve.alias mapping `swiper` → that exact file path. Deleting it broke the module alias, causing 5 test files to fail with "Failed to resolve import 'swiper'".

The lesson: a file can be "unused" by source code but critical for build/test config. Aliases, path mappings, symlinks, and include/exclude patterns in config files create invisible dependency chains.

### Suggested Action
Before deleting any file, run:
```bash
grep -rn "path/to/file" *.config.js *.config.ts *.json .dockerignore .gitignore --exclude-dir=node_modules
```
This catches aliases (vitest, webpack, rollup, tsconfig), Dockerfile COPY targets, and gitignore references.

### Metadata
- Source: error
- Related Files: `vitest.config.js`, `src/mocks/swiper-mock.js`
- Pattern-Key: config.alias-dependency
- See Also: ERR-20260725-002
- Recurrence-Count: 1
- First-Seen: 2026-07-25
- Last-Seen: 2026-07-25

---

## [LRN-20260725-003] best_practice

**Logged**: 2026-07-25T18:00:00Z
**Priority**: high
**Status**: pending
**Area**: frontend

### Summary
Always track setTimeout/setInterval handles and clear them in cleanup — leaked timers crash after environment teardown

### Details
The modal code in `openTimelineModal` used `setTimeout(fn, 10)` for a CSS transition delay but never stored the handle or cleared it. After all tests passed (75/75), the timer fired during jsdom teardown when `document` no longer existed, causing `ReferenceError: document is not defined`. This blocked `npm publish` in CI.

This is a general pattern: any code that schedules async work must track the timer ID and clear it during cleanup/destroy. The callback should also guard against missing DOM/environment.

### Suggested Action
For any setTimeout/setInterval in library code:
1. Store the handle in a module-level or instance-level variable
2. Clear it in the corresponding close/destroy/cleanup function
3. Guard the callback: `if (typeof document === 'undefined' || !document.body) return;`

### Metadata
- Source: error
- Related Files: `src/js/features/modals.js`
- Pattern-Key: runtime.timer-leak
- See Also: ERR-20260725-003
- Recurrence-Count: 1
- First-Seen: 2026-07-25
- Last-Seen: 2026-07-25

---

## [LRN-20260725-004] correction

**Logged**: 2026-07-25T23:23:00Z
**Priority**: high
**Status**: pending
**Area**: docs

### Summary
Do not post local machine paths or private environment-specific paths on public sites like GitHub

### Details
Suggested publishing an OpenClaw skill to a local path (`~/.openclaw/workspace/skills/skills-creator/`) in a public GitHub issue. The user corrected me: local paths only exist on the current machine and are not meaningful to the public. Public issues should use portable references (e.g. "ClawHub" or generic descriptions) instead of hardcoded local filesystem paths.

### Suggested Action
When writing public-facing content (GitHub issues, PRs, docs, public comments):
- Replace local paths like `~/.openclaw/workspace/skills/...` with generic terms like "OpenClaw skill" or "ClawHub"
- Avoid references to `/home/ken/...`, `~/.openclaw/...`, or any machine-specific directories
- Keep local workspace paths in local notes, private messages, or TOOLS.md/MEMORY.md — never in public GitHub issues

### Metadata
- Source: user_correction
- Related Files: `~/.openclaw/workspace/.learnings/LEARNINGS.md`
- Pattern-Key: docs.local-path-exposure
- Recurrence-Count: 1
- First-Seen: 2026-07-25
- Last-Seen: 2026-07-25

---

## [LRN-20260727-001] best_practice

**Logged**: 2026-07-27T10:15:00Z
**Priority**: high
**Status**: promoted
**Area**: config

### Summary
Third-party skill modifications must be documented in a SKILL_MODIFICATIONS.md file inside the skill directory, so patches can be re-applied after ClawHub updates

### Details
Patched the `openclaw-nextcloud` skill's `nextcloud.js` to fix 4 Deck DELETE operations that returned 403 Forbidden on Nextcloud 34.0.2 (changed `this._headers` to `this._jsonHeaders` for Content-Type). The skill is installed from ClawHub — if it gets updated/reinstalled, the patch would be silently overwritten.

Created `SKILL_MODIFICATIONS.md` inside the skill folder documenting: what was changed, why (Nextcloud 34.0.2 requires Content-Type on DELETE), exact patch (4 line changes), re-apply instructions, and a verification command. Also updated TOOLS.md to reference this as a local patch.

### Suggested Action
When modifying any third-party skill installed from ClawHub or npm:
1. Create `SKILL_MODIFICATIONS.md` in the skill directory
2. Document: what changed, why, exact patch, re-apply steps, verification
3. Reference the modification in TOOLS.md
4. After any skill update, check if patches need re-application

### Metadata
- Source: conversation
- Related Files: `skills/openclaw-nextcloud/SKILL_MODIFICATIONS.md`, `skills/openclaw-nextcloud/scripts/nextcloud.js`, `TOOLS.md`
- Pattern-Key: config.third-party-patch-tracking
- Recurrence-Count: 1
- First-Seen: 2026-07-27
- Last-Seen: 2026-07-27
- **Promoted**: TOOLS.md, SKILL_MODIFICATIONS.md

---

## [LRN-20260727-002] best_practice

**Logged**: 2026-07-27T10:15:00Z
**Priority**: high
**Status**: pending
**Area**: tools

### Summary
Shell quoting breaks multi-line markdown content passed as CLI arguments — use file-based input instead

### Details
When passing multi-line markdown descriptions to the Nextcloud CLI tool's `--description` flag, shell quoting consistently corrupts the content:
- Heredoc `$(cat /tmp/file)` approach: works but fragile (special chars, quotes, em-dashes can break)
- Direct string in shell: newlines get mangled, special characters cause parse errors
- Variable expansion: `DESC=$(cat file)` then `--description "$DESC"` — works for simple content but still vulnerable to shell interpretation of `$`, backticks, etc.

This caused multiple issues during the Pushupman Deck card setup session: stray characters in descriptions, failed commands from quoting mismatches, duplicate cards created during a haywire episode.

### Suggested Action
For any CLI tool that accepts multi-line content (descriptions, notes, file content):
1. Write content to a temp file first (`write` tool or editor)
2. Pass through the `format` tool: `--description "$(format /tmp/desc.md)"`
3. Double quotes around `$(...)` are REQUIRED — without them the shell word-splits
4. See `docs/format-tool.md` and `scripts/text-formatter/README.md` for details

**Resolved**: Built `format` (`scripts/text-formatter/format.py`, installed at `/usr/local/bin/format`) specifically to solve this. Escapes `$`, `` ` ``, `\` for safe use inside `"$(...)"` substitution. Tested and working for Nextcloud Deck card creation.

### Metadata
- Source: error
- Related Files: `skills/openclaw-nextcloud/scripts/nextcloud.js`, TOOLS.md
- Pattern-Key: shell.multiline-quoting
- See Also: TOOLS.md ("Do NOT pipe command stdout into a python3 heredoc")
- Recurrence-Count: 6
- First-Seen: 2026-07-26
- Last-Seen: 2026-07-27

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

## [LRN-20260727-004] best_practice

**Logged**: 2026-07-27T16:30:00Z
**Priority**: high
**Status**: pending
**Area**: docs

### Summary
Keep injected context files (MEMORY.md, TOOLS.md, AGENTS.md, SOUL.md, USER.md) compact — link to docs/ sub-documents for detail, don't inline it

### Details
Per OpenClaw best practices, the top-level workspace files that get injected into every session's context should be tight pointers with links to detail. Bloated files waste tokens every turn.

We achieved a 38% reduction in total injected context (35.7KB → 22KB):
- TOOLS.md: 16.8KB → 5.4KB (68% cut) — extracted to docs/github-workflow.md, docs/dev-workspace.md, docs/deck-methodology.md, docs/hostinger-api.md, docs/format-tool.md
- SOUL.md: 4.9KB → 1.9KB (61% cut) — closing phrase repertoire extracted to docs/closing-phrases.md
- Other files unchanged (already reasonable size)

The pattern: top-level file has a one-liner reminder + link to docs/ detail file. Detail files are only loaded when the agent needs them, not injected every turn.

### Suggested Action
When adding new gotchas or detailed instructions:
1. Add a one-line pointer in the top-level file
2. Write the full detail in docs/<topic>.md
3. Never let a top-level file grow past ~6KB without extracting

### Metadata
- Source: conversation
- Related Files: TOOLS.md, SOUL.md, docs/*.md
- Pattern-Key: docs.compact-context-files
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

## [LRN-20260727-006] knowledge_gap

**Logged**: 2026-07-27T16:30:00Z
**Priority**: high
**Status**: pending
**Area**: config

### Summary
LRN-20260724-011 is outdated — OpenClaw memory_search now uses LOCAL embedding model, not OpenAI

### Details
Entry LRN-20260724-011 says "OpenClaw memory_search/index requires an OpenAI API key we don't have — ignore any gateway messages telling you to run openclaw memory index." This was correct at the time (July 24), but we now have a local embedding model (`nomic-embed-text-v1.5.Q5_K_M.gguf` via `node-llama-cpp`). No external API key is needed.

The index was rebuilt 2026-07-26 after a provider/model change broke the previous one (built with ollama/gemma4:cloud). Current setup uses the local model and works without any external API calls.

### Suggested Action
1. Update LRN-20260724-011 status to `resolved` with resolution details
2. Update TOOLS.md and MEMORY.md to reflect the local embedding model (already done — MEMORY.md has "Memory Search — LOCAL EMBEDDING MODEL" section)
3. `openclaw memory status --index --agent main` is now a valid diagnostic command if the index breaks

### Metadata
- Source: conversation
- Related Files: MEMORY.md, TOOLS.md
- Pattern-Key: memory.local-embedding-model
- See Also: LRN-20260724-011
- Recurrence-Count: 1
- First-Seen: 2026-07-27
- Last-Seen: 2026-07-27

---

## [LRN-20260726-001] correction

**Logged**: 2026-07-26T07:19:00Z
**Priority**: high
**Status**: pending
**Area**: tools

### Summary
10-day forecast skill was served with stale cache (4+ days old) instead of silently refreshing and outputting fresh data — violated two skill rules simultaneously

### Details
The `10day-forecast` skill has two explicit behavioral rules:
1. **Refresh threshold**: Run `fetch.py` if cache is missing OR `fetched_at` is >24h old (not 4 days).
2. **Silent output**: Do all cache-check/refresh internally; output ONLY the forecast. Never mention cache age, fetch dates, or the refresh process in chat. "Result-only; Ken considers that narration noise."

In a previous session (session lost), the agent violated both rules:
- Served a 4+ day stale cache without refreshing (threshold was 24h, not 4 days)
- Possibly narrated about the cache/refresh process instead of just giving the forecast

Root cause: **Ken switches models and starts new sessions frequently** — each is a cold start with no carried-forward knowledge. The agent didn't read the SKILL.md before acting because it had no memory of the skill's rules from prior sessions. The rules were written down in the SKILL.md file, but the agent has to *actively read* that file to know them. Jumping straight to "user asked for forecast → read cache → output" without first reading the skill instructions means it doesn't know the 24h threshold or the silence rule.

This is a systemic issue, not a one-off mistake: any model/session reset can cause the same gap if the agent skips the startup read cycle.

### Suggested Action
1. **Always read SKILL.md before acting on a skill request** — don't assume you remember the rules
2. **Follow the exact cache-refresh flow**: read cache → check `fetched_at` → if >24h, silently run fetch.py → read fresh cache → output forecast only
3. **Never mention cache mechanics in chat** — result-only output per SKILL.md
4. Consider adding a more explicit cache-age check step to the skill's chat behavior section

### Metadata
- Source: user_correction
- Related Files: `skills/10day-forecast/SKILL.md`, `skills/10day-forecast/fetch.py`, `skills/10day-forecast/10-day-weather.json`
- Pattern-Key: skill.cache-refresh-not-followed
- Recurrence-Count: 1
- First-Seen: 2026-07-26
- Last-Seen: 2026-07-26

---

## [LRN-20260729-001] correction

**Logged**: 2026-07-29T02:45:00Z
**Priority**: low
**Status**: pending
**Area**: frontend

### Summary
User clarified that repeated inbound messages were gateway fan-out, not duplicate user sends.

### Details
I assumed the user had sent duplicate messages because the same request appeared multiple times in the inbound context. I mentioned this in my reply. The user corrected me, stating it was something I was seeing from the gateway and that they did not see duplicates.

### Suggested Action
Do not mention "duplicate messages" to the user unless they explicitly report duplicates. Treat repeated inbound context blocks as gateway/metadata artifacts.

### Metadata
- Source: user_feedback
- Related Files: n/a
- Tags: communication, gateway
- Pattern-Key: communication.gateway-fanout
- Recurrence-Count: 1
- First-Seen: 2026-07-28
- Last-Seen: 2026-07-28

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
