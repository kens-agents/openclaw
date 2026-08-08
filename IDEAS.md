
## [IDEA-024] Organize Hostinger scripts under workspace/scripts/hostinger/
- **What:** Reorganize Hostinger-related scripts (SSH, SCP, email API, etc.) into a dedicated subdirectory under workspace/scripts/hostinger/ to improve structure and discoverability. This would involve moving existing scripts and updating all documentation, tool references, and skill files that point to the old locations.
- **Why:** Current Hostinger scripts are scattered across various locations (some in workspace/scripts/, others in workspace/scripts/hostinger/email-api/, etc.). A unified structure would make maintenance easier and reduce confusion.
- **Note:** The .state directory usage for monitoring scripts is acceptable for now but should be reconsidered during this reorganization — perhaps moving state files to workspace/memory/ with descriptive names (email_state.json, pr_status.json, etc.) to keep them separate from OpenClaw's internal state.
- **Status:** suggested