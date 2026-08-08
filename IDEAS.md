
## [IDEA-025] Document PR monitoring script + reorganize GitHub scripts

- **What:** 
  1. Document the `check_pr_status.py` script (now fixed and made generic) in a Tools & Ops manual (e.g., `docs/tools-and-ops.md` or a section in `TOOLS.md`) — including usage examples for monitoring PRs in any repo.
  2. Eventually, reorganize all GitHub-related scripts (`check_pr_status.py`, any future GitHub scripts) under `scripts/github/` for consistency. The Hostinger scripts reorganization (IDEA-024) provides a precedent for this kind of grouping.
- **Why:** The PR monitoring script is now generic (CLI args for `--repo`, `--pr`, `--state-file`, `--debug`) but undocumented. As more GitHub automation scripts are added, having them in a logical grouping under `scripts/github/` will improve discoverability and maintenance.
- **Status:** suggested
- **Defer:** Just capturing the idea now — no work until we have more GitHub scripts to justify the reorganization, and a tools manual is planned.

## [IDEA-024] Organize Hostinger scripts under workspace/scripts/hostinger/
- **What:** Reorganize Hostinger-related scripts (SSH, SCP, email API, etc.) into a dedicated subdirectory under workspace/scripts/hostinger/ to improve structure and discoverability. This would involve moving existing scripts and updating all documentation, tool references, and skill files that point to the old locations.
- **Why:** Current Hostinger scripts are scattered across various locations (some in workspace/scripts/, others in workspace/scripts/hostinger/email-api/, etc.). A unified structure would make maintenance easier and reduce confusion.
- **Note:** The .state directory usage for monitoring scripts is acceptable for now but should be reconsidered during this reorganization — perhaps moving state files to workspace/memory/ with descriptive names (email_state.json, pr_status.json, etc.) to keep them separate from OpenClaw's internal state.
- **Status:** suggested