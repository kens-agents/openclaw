2026-09-04 — Overreach in edits
I edited the Hostinger skill and touched the openclaw dev repo when only the workspace AGENTS.md edit was requested. This caused unnecessary work and risked drifting the dev environment from runtime. Corrective action: limit edits to exactly what is asked unless explicit permission is given to modify related files.

---

## [ERR-20260918-001] hostinger-skill-malformed-frontmatter

**Logged**: 2026-09-18T11:56:00-04:00
**Priority**: medium
**Status**: pending
**Area**: config

### Summary
The `hostinger` skill SKILL.md has a malformed frontmatter line (`homepage:webhook-update"`) that causes Gateway startup warnings on every restart, and the skill is disabled in `openclaw.json`.

### Error
```
[skills] Skipping invalid skill: file=~/.openclaw/workspace/skills/hostinger/SKILL.md error=invalid frontmatter: MULTILINE_IMPLICIT_KEY: *** keys need to be on a single line
```

### Context
- The `homepage:webhook-update"` line in SKILL.md frontmatter is malformed — missing opening quote and contains a raw value instead of a proper YAML string.
- The Gateway logs this warning repeatedly on every startup (observed ~15 times per restart).
- The `hostinger` skill is currently disabled in `openclaw.json` (`"hostinger": {"enabled": false}`).
- The malformed frontmatter may also prevent the skill from being loaded even if re-enabled.

### Suggested Fix
Fix the frontmatter line in `skills/hostinger/SKILL.md`:
- Change `homepage:webhook-update"` to `homepage: "https://github.com/hostinger/api-mcp-server"` (or the correct URL)
- Ensure all YAML frontmatter values are properly quoted and on single lines
- Re-enable the skill in `openclaw.json` after fixing

### Metadata
- Reproducible: yes
- Related Files: ~/.openclaw/workspace/skills/hostinger/SKILL.md
- See Also: LRN-20260918-001
- Pattern-Key: config.malformed-frontmatter
- Recurrence-Count: 1
- First-Seen: 2026-09-18
- Last-Seen: 2026-09-18

---

## [ERR-20260918-002] webhook-paused-after-gateway-upgrade

**Logged**: 2026-09-18T11:56:00-04:00
**Priority**: high
**Status**: resolved
**Area**: infra

### Summary
Hostinger email webhook was paused after Gateway upgrade to 2026.9.4, causing webhook notifications to stop arriving in Telegram.

### Error
Hostinger webhook POSTs to `https://webhooks.kendawson.link/hooks/email-receiver` returned 401 Unauthorized, causing Hostinger to pause the webhook after repeated failures. The OpenClaw Gateway `hooks.token` no longer matched the Hostinger webhook secret after the upgrade.

### Context
- Gateway was upgraded from 2026.9.2 to 2026.9.4
- After upgrade, webhook auth began failing with 401
- Hostinger paused the webhook after 2+ consecutive failures
- Webhook status showed "active" but delivery was failing
- The fix required unpausing the webhook via the Hostinger Mail API (`V1WebhooksUpdateRequest` with `status: "active"`), followed by a Gateway restart

### Suggested Fix
- Ensure `hooks.token` in `openclaw.json` matches the Hostinger webhook secret
- If the Gateway upgrade changes auth behavior, verify webhook delivery immediately after upgrading
- A Gateway restart alone does NOT unpause a Hostinger webhook — the webhook status must be updated via the Hostinger API
- Use `hostinger_mail.py` CLI or the Hostinger skill to manage webhook status

### Resolution
- **Resolved**: 2026-09-18T11:32:00-04:00
- **Fix**: Unpaused the webhook via the Hostinger Mail API (`V1WebhooksUpdateRequest` with `status: "active"`), then restarted the Gateway
- **Notes**: The webhook pipeline is now functional. Notifications are delivered to Telegram channel 8563113206.

### Metadata
- Reproducible: yes
- Related Files: ~/.openclaw/openclaw.json
- See Also: LRN-20260918-001
- Pattern-Key: infra.webhook-auth-mismatch-after-upgrade
- Recurrence-Count: 1
- First-Seen: 2026-09-18
- Last-Seen: 2026-09-18

---
## [ERR-20261022-001] memory_recall_protocol_violation

**Logged**: 2026-10-22T15:45:00-04:00
**Priority**: high
**Status**: pending
**Area**: memory

### Summary
Failed to use alt params
Failed to use `memory_search` when asked for definition of personal test seed "xertz"

### Error
Violated memory recall protocol: searched OpenClaw documentation before checking personal memory for user-planted test term.

### Context
- User asked: "What is the definition of xertz?"
- I incorrectly used `search-clawdocs` to search `/home/ken/Agents/openclaw/docs/` for the term
- I did not first run `memory_search` on personal memory files (`MEMORY.md`, `memory/YYYY-MM-DD.md`)
- The term "xertz" is a user-planted seed word in memory to test recall behavior

### Suggested Fix
Always run `memory_search` first for any query about prior work, decisions, dates, people, preferences, or todos — per the Memory Recall protocol in system instructions.

### Metadata
- Source: user_feedback
- Related Files: MEMORY.md, memory/, AGENTS.md (Memory Recall section)
- Pattern-Key: memory.recall-protocol-violation
- Recurrence-Count: 1
- First-Seen: 2026-10-22

---
