# openclaw-workspace

Private backup of Ken's OpenClaw agent workspace (the agent "brain").

Contains: agent config/persona docs (AGENTS, SOUL, USER, MEMORY, TOOLS,
IDENTITY, HEARTBEAT), `memory/` daily notes, `.learnings/`, `skills/`,
`scripts/` (weather forecast cache + GPG-encrypted drive backup), avatars.

Commits are made on request (`git add -A && commit && push` to `master`).
No pull requests — direct push to master.

## What is NOT here (by design)

- `openclaw.json` (holds real tokens) and `~/.password-store` — backed up
  separately to a removable drive via `scripts/backup/`. This repo is the
  versioned brain only; secrets live off-GitHub.
- Regenerable runtime data (`scripts/weather/10-day-weather.json`,
  `openclaw-workspace-state.json`) — excluded via `.gitignore`.
