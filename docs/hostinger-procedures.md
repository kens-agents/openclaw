# Hostinger Procedures

All Hostinger tooling is consolidated into a self-contained skill:
`skills/hostinger/`. To check email, list domains, register WHOIS profiles,
manage DNS, or securely transfer files, use the **hostinger skill** — it maps
intent to action and dispatches to the appropriate scripts automatically.

- See `skills/hostinger/SKILL.md` for full tool inventory and usage.
- **Host:** `212.85.28.142`, Port: `65002`, User: `u910342463`
- **Boundaries:** Only access the directory of the site we're working on.
- **Auth:** `pass show hostinger-api-token-email` for mail; `pass show hostinger-api-token` for MCP server. Never confuse the two.
- **Safety:** 3-retry send cap, 15-min duplicate cooldown, mandatory signature (enforced in the skill's mail CLI).
- **GPG keyring check:** `check_email.py` pre-checks GPG unlock status via `pass show test/secret` before attempting mail access. If the keyring is locked (auto-locks after 24h), the script exits early with `GPG keyring is locked. Email check couldn't proceed.` and exit code 1, rather than failing with a cryptic mail-CLI auth error.