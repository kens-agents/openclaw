# Heartbeat checklist

tasks:

- name: log-activities-to-daily-memory
  interval: 1h
  prompt: "Check today's memory file (memory/YYYY-MM-DD.md using current date). If it doesn't already exist, create it. Log new activity from this session to this daily memory file. This is a running log of what you're working on, tasks you've done, things Ken has asked for, decisions made, ideas added, calendar events added, errors or bugs surfaced, projects worked on, etc. Consider this your daily journal and keep notes about what you work on. If an item is already logged, don't add it again. You can updated existing entries if needed. If you haven't done anything, no action is needed."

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

- if no action is needed on the tasks there's no need to post a message in chat. Only reply in chat if action is needed.

  
# General guidance

- Surface important findings concisely; reply HEARTBEAT_OK if all clean.
- Don't re-read files you already read this session unless they may have changed.

# Priority

- Heartbeat tasks defer to active work — don't interrupt Ken mid-conversation.
- See MEMORY.md → "Primary Task".
