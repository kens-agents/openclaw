## [IDEA-018] v1.1 improvements for idea-manager: security audit fixes + SKILL.md clarity

**Logged**: 2026-08-23T14:11:09Z
**Status**: completed
**Area**: clawhub,publishing,security,docs
**Decision**: Shipped idea-manager v1.1.1: all 6 security audit findings fixed, audit passed green, published and installed from ClawHub.

---

## [IDEA-015] Audit the 10day-forecast skill for potential publishing

**Status**: completed
**Decision**: Skill hardening approach finalized in mini-spec: three-script model (fetch.py unchanged, new output.py with templates, new temporary log_conditions.py), first-run config via settings.json, template-based output, US-only for V1.

---

## [IDEA-012] IDEAS archive for pruning completed items

**Status**: completed
**Decision**: Implemented via idea-manager archive command, which moves completed entries to memory/IDEAS-Archive-YYYY-MM-DD.md and reindexes remaining IDs. Archive files already exist (2026-08-10, 2026-08-22). Root-level location in memory/ confirmed acceptable by user.

---

## [IDEA-006] Ensure forecast emoji is consistent across all days

**Status**: completed
**Decision**: Emoji mapping approach finalized: 2-week empirical data collection via log_conditions.py, then build CONDITION_EMOJI_MAP from real data.

---
