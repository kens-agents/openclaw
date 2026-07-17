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

## [LRN-20260717-001] best_practice

**Logged**: 2026-07-17T12:38:00-04:00
**Priority**: high
**Status**: pending
**Area**: config

### Summary
GitHub org slugs are lowercase and may differ from the display name. Using the display name in API URLs returns Not Found / 0 repos.

### Details
- Display "EM3K" → slug `edumatic3k` (user wanted `em3k` but it was taken).
- Display "SOLACE Network" → slug `solacenetwork`.
- The 5 fine-grained PATs (`github-pat-<name>` in `pass`) all authenticate as `kendawson-online`; each is scoped to one org. Verify the real slug via `GET /user/orgs` before assuming an org is empty.
- This cost a false "0 repos" reading on SOLACE Network until re-checked with the lowercase slug.

### Suggested Action
When an org appears empty, confirm the lowercase slug via `GET /user/orgs`. Keep correct slugs recorded in MEMORY.md GitHub section. Display names ("EM3K", "SOLACE Network") are fine for conversation/board titles; URLs must use the slug.

### Metadata
- Source: user_feedback + error
- Related Files: MEMORY.md (GitHub section), .learnings/ERRORS.md#ERR-20260717-SLUG
- Tags: github, org-slug, api
- See Also: ERR-20260717-SLUG
- Pattern-Key: api.missing-endpoint
- Recurrence-Count: 1
- First-Seen: 2026-07-17
- Last-Seen: 2026-07-17
---

## [LRN-20260717-002] best_practice

**Logged**: 2026-07-17T14:44:00-04:00
**Priority**: high
**Status**: pending
**Area**: infra

### Summary
APIs behind Cloudflare (e.g. Hostinger `developers.hostinger.com`) reject default script user-agents with HTTP 403 / Cloudflare Error 1010 before auth is even checked. Send a browser-like User-Agent to pass.

### Details
- `GET https://developers.hostinger.com/api/domains/v1/portfolio` with a valid Bearer token but Python `urllib`'s default UA returned `403 Error 1010 browser_signature_banned`.
- Adding header `User-Agent: Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/144.0.0.0 Safari/537.36` made the identical request return 200.
- The block is at the Cloudflare edge, not the API — so it looks like an auth/token failure but is not. Don't waste time debugging the token when it's really the UA.

### Suggested Action
When a token-authenticated API returns 403 with a Cloudflare error body (ray_id, error_code 1010), add a realistic browser User-Agent header and retry before assuming the token/scope is wrong. Applies to any Cloudflare-fronted API (incl. the future Hostinger Domains MCP handler — test its fetch UA).

### Metadata
- Source: error
- Related Files: scripts/hostinger/NOTES.md, scripts/hostinger/hostinger-domains-mcp-server.js
- Tags: cloudflare, user-agent, http-403, hostinger, api
- Pattern-Key: api.cloudflare-403
- Recurrence-Count: 1
- First-Seen: 2026-07-17
- Last-Seen: 2026-07-17
---
