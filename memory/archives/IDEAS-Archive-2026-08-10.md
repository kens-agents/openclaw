## [IDEA-024] Organize Hostinger scripts under workspace/scripts/hostinger/ — RESOLVED

**Status**: completed

- **What:** Reorganize Hostinger-related scripts (SSH, SCP, email API, etc.) into a dedicated subdirectory under workspace/scripts/hostinger/ to improve structure and discoverability. This would involve moving existing scripts and updating all documentation, tool references, and skill files that point to the old locations.
- **Why:** Current Hostinger scripts are scattered across various locations (some in workspace/scripts/, others in workspace/scripts/hostinger/email-api/, etc.). A unified structure would make maintenance easier and reduce confusion.
- **Note:** The .state directory usage for monitoring scripts is acceptable for now but should be reconsidered during this reorganization — perhaps moving state files to workspace/memory/ with descriptive names (email_state.json, pr_status.json, etc.) to keep them separate from OpenClaw's internal state.

---

## [IDEA-023] Clarify internet-time skill script location in SKILL.md — RESOLVED

**Status**: completed

- **What:** The `internet-time` skill SKILL.md shows `scripts/get_swatch_time.py` as a relative path but doesn't clarify how to locate or run the script. Users trying to run it directly get a "No such file or directory" error because they don't know the script lives inside the skill's own directory tree.
- **Why:** The SKILL.md should make it clear that `scripts/` is relative to the skill's directory, not the workspace root. Since this is a public ClawHub skill, the fix should keep paths relative and add clarifying instructions (e.g. "run from the skill directory" or "the script is at `<skill-dir>/scripts/get_swatch_time.py`") rather than adding an absolute path that would be wrong on other machines.
- **Resolution (2026-08-06):** Fixed in v1.0.6 upload. Added a "Usage Notes" section that explicitly explains `scripts/` is relative to the skill directory, with examples for running from skill root vs. workspace root. Also fixed unicode corruption (garbled replacement chars before emoji), added Quick Reference table, Error Handling section, and Security Disclaimers. Changes committed and pushed to `github.com/kens-agents/internet-time` (master, commit `4d5d565`).

---

## [IDEA-020] Workspace Context Audit — RESOLVED

**Status**: completed

- **What:** A reusable procedure (local skill, unpublished) for auditing workspace context files against official OpenClaw best practices. Ensures injected files stay lean and offloaded docs stay current.
- **Procedure:**
  1. Inventory the important workspace files (MEMORY.md, TOOLS.md, AGENTS.md, SOUL.md, USER.md, BOOT.md, HEARTBEAT.md, IDENTITY.md)
  2. Read official OpenClaw docs for each file's purpose, budget, and best practices
  3. Review existing offloaded docs in `workspace/docs/` for completeness and staleness
  4. Review each system file for content that could be compressed or offloaded to `docs/`
  5. Create or update offloaded documents as needed
  6. Replace inlined content with links to offloaded docs
  7. Review README.md (operations manual) for outdated info
- **Why:** Workspace files are injected into every agent session. If they bloat, they waste token budget and may get truncated. The official docs have specific guidance (USER.md has a 4KB cap, directive format with observed dates; SOUL.md should be behavioral not encyclopedic; MEMORY.md should be curated not diary-style). A periodic audit keeps things tight.
- **Ongoing concern:** Automated scripts (e.g. `promote_scan.py`, `promote_to_memory.py`) can grow MEMORY.md over time by promoting entries from daily notes and learnings. Without periodic pruning, the file will eventually exceed its bootstrap budget and get truncated. This skill should be run periodically (e.g. monthly or when MEMORY.md exceeds ~50% of budget) to keep it lean.

---

## [IDEA-016] Re-evaluate name and keywords for internet-time skill — RESOLVED

**Status**: completed

- **What:** The current name "internet-time" is descriptive but may not be easily discoverable on ClawHub. Consider alternative names (e.g. "swatch-beats", "beat-time") and add more keywords/tags to improve searchability (e.g. "swatch", "beats", "clock", "time-zone-free", "global-time").
- **Why:** ClawHub search is vector-based — better keywords and a more specific name could help users find it. "Internet time" is generic; "swatch beats" is more distinctive.
- **Resolution:** Added `--topics "swatch,beats,time,clock,internet-time"` on publish (v1.0.2). The skill now categorizes under "swatch" on the publisher profile page. Name stays as "internet-time" for now — it's clear and the topics handle discoverability.

---

## [IDEA-007] Publish the meta-tool as a "docs-to-skill" generator skill

**Status**: completed

- **What:** Publish the meta-tool for creating skills from documentation sources as a reusable skill on ClawHub
- **Why:** So other users can generate documentation skills from their own documentation sources

---

## [IDEA-004] Hostinger official MCP server adoption — RESOLVED

**Status**: completed

- **What:** set up Hostinger's official **`hostinger-api-mcp`** (self-hosted Node, 139 tools / 8 binaries) to give agents access to Ken's Hostinger account — domains, hosting, VPS, DNS, websites. Use it INSTEAD of rolling our own per-function tools (our custom 3-tool read-only server is deprecated, done-for-now).
- **Sequencing (Ken's takeaway 2026-07-18):** this is the FIRST Hostinger MCP step. Adopt `hostinger-api-mcp` before anything else Hostinger-MCP. It does NOT include Agentic Mail (separate server — see IDEA-007).
- **Token discipline:** source `HOSTINGER_API_TOKEN` from `pass show hostinger-api-token`; never hardcode in openclaw.json.

---

## [IDEA-003] Memory promote-scan: auto-promote clear-cut facts

**Status**: completed

- **What:** currently report-only. Could allow auto-promotion of unambiguous durable facts (e.g. "branch protection verified on 7 repos") into MEMORY.md without manual approval.
- **Why:** reduces friction; some facts are obviously durable.

---
