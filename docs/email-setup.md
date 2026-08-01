# Email Setup

Agent email configuration and mailbox routing. See `TOOLS.md` for operational commands.

## Mailboxes

| Address | Type | Purpose |
|---------|------|---------|
| `ken@kendawson.online` | Ken's personal | Default "email me" target for files/text |
| `hahanospam@gmail.com` | Ken's Gmail | Use only when explicitly asked to send to Gmail |
| `agents@kendawson.cloud` | Agent mailbox | Agent's own Hostinger mailbox via Agentic Mail API |
| `bert@kendawson.cloud` | Agent public alias | Forwards to `agents@kendawson.cloud`. Use as public-facing address; never give out the main `agents@` account address |

## Key rules

- **Never give out `agents@kendawson.cloud`** — use `bert@kendawson.cloud` as the public-facing address to protect the privacy of the actual inbox.
- **Previous mailbox** (`nextcloud@kendawson.cloud`) is no longer the agent's inbox. Himalaya is deprecated for agent email — may be repurposed later for a different account (e.g. Gmail).
- **`email-pass` in `pass`** holds the password for `agents@kendawson.cloud` (agent's own mailbox). The agent no longer has access to the Nextcloud inbox password — Ken will change that separately.
