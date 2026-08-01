# Credentials Reference

All credentials stored in Linux `pass`. Refreshed 2026-07-16.

## Entries

| Entry | Purpose |
|-------|---------|
| `brave-search-api-key` | Brave search API |
| `email-pass` | Password for agents@kendawson.cloud |
| `email-user` | Username (agents@kendawson.cloud) |
| `github-pass` | GitHub personal account PAT |
| `github-url` | GitHub base URL |
| `github-user` | GitHub username |
| `nextcloud-token` | Nextcloud app password |
| `nextcloud-url` | Nextcloud URL |
| `nextcloud-user` | Nextcloud username |
| `telegram-bot` | Telegram bot token |
| `telegram-id` | Telegram user ID |
| `openclaw-auth-token` | OpenClaw auth token |
| `hostinger-api-token` | Hostinger API (full-access, MCP) |
| `hostinger-api-token-email` | Hostinger Agentic Mail API (scoped to mailbox) |
| `test/secret` | Testing/verification |

## GPG unlock

GPG agent may time out. Ken must re-unlock via `~/bin/startup-gpg.sh`. If `pass show` fails with a GPG prompt, flag it rather than retrying blindly.

## Shell gotchas

- **Do NOT nest `$(pass show <name>)` inside heredoc or `export TOKEN=$(...)` lines** — bash throws syntax error. Write token to temp file first, read it, delete temp file.
- Simple `export X="$(pass show ...)"` on its own line is fine.
