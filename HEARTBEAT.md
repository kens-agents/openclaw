# Heartbeat checklist

tasks:

- name: learnings-and-memory-review
  interval: 4h
  prompt: "Read .learnings/LEARNINGS.md, .learnings/ERRORS.md, and today's memory note (memory/YYYY-MM-DD.md using current date). If anything is relevant to current work or needs action, surface it. If nothing is relevant, no action needed."

- name: skill-awareness-scan
  interval: 12h
  prompt: "Scan skills/ directory for SKILL.md files. If any skill has been updated or you haven't reviewed it recently, read the SKILL.md. If all skills are familiar and unchanged, no action needed."

- name: workspace-docs-review
  interval: 24h
  prompt: "Read docs/ folder files and verify workspace root docs (AGENTS.md, TOOLS.md, MEMORY.md) are still current. Check for any new files that weren't there before. If nothing changed or needs updating, no action needed."

- name: weather-cache-freshness
  interval: 12h
  prompt: "Check the modification time of skills/10day-forecast/10-day-weather.json. If it's more than 24 hours old, run: python3 /home/ken/.openclaw/workspace/skills/10day-forecast/fetch.py to refresh it. If the cache is fresh, no action needed."

- name: dreaming-status-check
  interval: 24h
  prompt: "Run `openclaw memory status --deep` and check: (1) Is dreaming enabled in openclaw.json? (2) Are there any errors in the dreaming sweep? (3) Has the first sweep run yet (check for DREAMS.md and memory/.dreams/)? If everything looks clean, no action needed. If there are issues, surface them."

  - name: check-pr-status-openclaw-nextcloud
    interval: 6h
    prompt: "Execute the script at /home/ken/.openclaw/workspace/scripts/check_pr_status.py. If it outputs any message, share that message with me as it indicates a PR status change for keithvassallomt/openclaw-nextcloud PRs #15 or #16."
# General heartbeat guidance

- If a task above surfaces something important, alert Ken concisely.
- If all tasks show nothing needing attention, reply HEARTBEAT_OK.
- Don't re-read files you already read this session unless they may have changed.
