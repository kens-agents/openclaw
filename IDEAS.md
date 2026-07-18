# IDEAS.md — Forward-Looking Ideas & Plans

Working notes for things we *might* build, improve, or investigate later.
Not a task list (use Nextcloud Deck for live project tracking). This is the
"parking lot" for concepts that aren't actionable yet but are worth not forgetting.

Format: `## [IDEA-<n>] Title` → what it is, why, status.

---

## [IDEA-001] Rotate / archive scan-log.jsonl
- **What:** `scripts/memory/scan-log.jsonl` is append-only (one line per cron run, ~90/month). Add rotation: when it exceeds N lines (or monthly), move current to `scan-log-YYYY-MM.jsonl` and start fresh.
- **Why:** prevents unbounded growth; keeps the run trail readable + greppable.
- **Status:** pending. Not urgent — file is tiny. Revisit when it gets noisy or we want monthly history.

## [IDEA-002] Memory promote-scan: multi-channel delivery
- **What:** cron `memory-promote-scan` currently announces only to Telegram. If Ken is on the web UI (different session/channel), he misses it. Could add a second delivery target or broadcast to all active sessions.
- **Why:** Ken sometimes works from web UI, not just phone/Telegram.
- **Status:** deferred (Ken chose Telegram-only for now, 2026-07-18). Revisit if he starts using web UI as primary.

## [IDEA-003] Memory promote-scan: auto-promote clear-cut facts
- **What:** currently report-only. Could allow auto-promotion of unambiguous durable facts (e.g. "branch protection verified on 7 repos") into MEMORY.md without manual approval.
- **Why:** reduces friction; some facts are obviously durable.
- **Status:** not recommended yet — auto-editing standing rules is risky. Keep human-in-loop until trust is earned.

## [IDEA-004] Hostinger official MCP server adoption
- **What:** replace the custom 3-tool read-only Hostinger server with Hostinger's official `api-mcp-server` (hundreds of functions). Token discipline carries over (source from `pass`, never in openclaw.json).
- **Why:** stop hand-rolling functions; get full domain/hosting/VPS/DNS coverage out of the box.
- **Status:** planned (decided 2026-07-17). Do when we next touch Hostinger MCP work. The custom server stays as-is, deprecated, not expanded.

## [IDEA-005] SOLACE Network (long-term north-star)
- **What:** Ken's long-term vision — build his own OS + networking protocol under the SOLACE Network umbrella. Already a card on the Deck `Projects` board (Long Term stack).
- **Why:** stated aspiration; not a task yet.
- **Status:** dream/aspiration only. Do NOT scaffold until Ken explicitly starts it.

## [IDEA-006] Nextcloud Tasks skill
- **What:** a dedicated skill for interacting with Nextcloud **Tasks** (VTODO) — list/add/update tasks, beyond the existing calendar + files coverage in the openclaw-nextcloud skill.
- **Why:** Ken asked (2026-07-15) whether a skill for Nextcloud tasks would make them easier to access "in the future." Currently the skill covers calendars + files, not tasks.
- **Status:** suggested (Ken floated it). Not built. Revisit if Ken wants faster task access; could extend the existing openclaw-nextcloud skill or be standalone.

## [IDEA-007] Hostinger Agentic Mail trial
- **What:** actually try Hostinger's **Agentic Mail** — its OWN Hostinger-hosted MCP server (separate from `hostinger-api-mcp`, independent setup). A feature inside Hostinger Email (Business/Premium plans) that gives agents a mailbox. Full REST API docs: api.mail.hostinger.com.
- **Resolved 2026-07-18 (finding):** Hostinger has TWO separate MCP servers that do NOT overlap: (1) `hostinger-api-mcp` (self-hosted Node, 139 tools / 8 binaries) — does NOT include mailbox/email send-receive tools; (2) Agentic Mail MCP Server (Hostinger-hosted) — the mailbox feature. So adopting the official API server does NOT give Agentic Mail; they need separate setup.
- **Why:** Ken wanted to know if the official MCP includes Agentic Mail (Nextcloud Task, now completed). Ken's likely path: a dedicated `agents@kendawson.cloud` mailbox so Agentic Mail experiments don't disturb `nextcloud` inbox.
- **Status:** finding captured; trial deferred. Do when Ken wants to experiment with agent-native email.

---

*(Add new ideas above this line. Keep entries short — what / why / status.)*
