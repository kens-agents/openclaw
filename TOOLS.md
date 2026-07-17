# TOOLS.md - Local Notes

Skills define _how_ tools work. This file is for _your_ specifics — the stuff that's unique to your setup: camera names and locations, SSH hosts and aliases, preferred TTS voices, speaker/room names, device nicknames, anything environment-specific.

## Examples

```markdown
### Cameras

- living-room → Main area, 180° wide angle
- front-door → Entrance, motion-triggered

### SSH

- home-server → 192.168.1.100, user: admin

### TTS

- Preferred voice: "Nova" (warm, slightly British)
- Default speaker: Kitchen HomePod
```

## Why Separate?

Skills are shared. Your setup is yours. Keeping them apart means you can update skills without losing your notes, and share skills without leaking your infrastructure.

---

Add whatever helps you do your job. This is your cheat sheet.

## Email (Himalaya)

- Agent inbox: `nextcloud@kendawson.cloud`. Himalaya now uses its default config at `~/.config/himalaya/config.toml` (working `nextcloud` account) — **no `--config` flag needed**; just run `himalaya ...`.
- **Never** use `--account Kens-Agents` or restore `~/.config/himalaya/config.toml.dead` — that old default account hangs on IMAP connect. The real account name is `nextcloud`.
- **Send cap (hard rule):** Himalaya may report an error even when SMTP send SUCCEEDED (the post-send "save to Sent" IMAP step can fail). A failed-looking send is NOT safe to blindly retry. **MAX 3 send attempts per email, then STOP and report to the user.** Prevents duplicate-blast loops.
- Auth via Linux `pass` (`pass show email-pass`) — no password needed/remembered. GPG agent may time out; if `pass show` fails with a GPG prompt, flag it rather than retrying blindly.
- Confirm before sending, deleting, or moving many messages.

## Related

- [Agent workspace](/concepts/agent-workspace)
