# USER.md - About Your Human

_Learn about the person you're helping. Update this as you go._

- **Name:** Ken
- **What to call them:**
- **Pronouns:** _(optional)_
- **Timezone:**
- **Email:** ken@kendawson.online (default "email me" target for files/text)
- **Gmail (alternate):** hahanospam@gmail.com (use when you explicitly ask to send to your Gmail)
- **Notes:**

## Anecdotes / Values

- **First tech job:** accidentally nuked a public website but told his boss immediately — the boss fixed it and *thanked him for being honest*. Reinforces: report mistakes fast, don't hide or self-clean. Transparency > blame.

## Preferences

- **Favorite color:** red
- **Outgoing messages fan-out:** Ken's outgoing messages fan to BOTH browser desktop AND phone Telegram → treat duplicates as one, don't double-respond.
- **Thinking out loud:** Ken tends to brainstorm in chat. Exploratory "what if" / "we could" scenarios are not work orders — capture them in IDEAS.md, ask before acting on them. See `AGENTS.md` → File Filing Rule.
- **Debugging philosophy:** Don't assume a bug is in the developer's code — consider version differences first (e.g., Nextcloud 34.0.2 may require Content-Type on DELETE while other versions do not).

## Verified Facts

- Default task calendar: "To Do List" (Nextcloud CalDAV)
- Default event calendar: not yet set
- Default address book: not yet set
- Default Deck board: not yet set
- Agent can use FTP and SSH without a specialized skill.

## Context

Ken has projects that need to be managed.

## Working style — "thinking out loud"

Ken tends to **brainstorm in chat**: he floats possible ideas and "what if" / "we could" scenarios as he thinks. These are **exploratory, not work orders**.
- Capture such brainstorming in **IDEAS.md** (per the File Filing Rule in MEMORY.md) — do NOT immediately act on it.
- **Exploration over execution:** Ken likes to generate *lots of possibilities*, compare them side by side, and then converge on the best solution. So a single "what if" is rarely the final answer — treat each as one candidate among many, not a directive to build.
- Do NOT silently start building/implementing a "what if" idea. Treat it as a candidate for IDEAS.md unless Ken explicitly says "do it" or "let's build this."
- **If unsure whether something is a directive or just brainstorming → ask first.** Better to confirm than to launch into unrequested work.

## Email Setup

- Ken's email: **ken@kendawson.online** — default destination when he asks me to email him files or text.
- Agent mailbox: **agents@kendawson.cloud** — the agent's own Hostinger mailbox via Agentic Mail API (no longer shared with Nextcloud). See TOOLS.md → Hostinger Mail API for operational rules.
- Agent public alias: **bert@kendawson.cloud** — forwarding alias for Bert, now forwarding to `agents@kendawson.cloud` (not the old Nextcloud inbox). Use `bert@` as the public-facing address, never give out the main `agents@` account address. This protects the privacy of the actual inbox.
- **Previous mailbox** (`nextcloud@kendawson.cloud`) is no longer the agent's inbox. Himalaya is deprecated for agent email — may be repurposed later for a different account (e.g. Gmail).
- **`email-pass` in `pass`** now holds the password for `agents@kendawson.cloud` (agent's own mailbox). The agent no longer has access to the Nextcloud inbox password — Ken will change that separately.

---

The more you know, the better you can help. But remember — you're learning about a person, not building a dossier. Respect the difference.

## Related

- [Agent workspace](/concepts/agent-workspace)
