---
name: "search-clawdocs"
description: "Unified OpenClaw documentation retrieval skill that searches the local OpenClaw docs checkout at /home/ken/Agents/openclaw/docs"
---

# Search ClawDocs Skill

## Purpose
Provides a unified workflow for finding and retrieving OpenClaw documentation from the local docs checkout at `/home/ken/Agents/openclaw/docs/`. Uses grep to search the local markdown files directly — no network requests needed.

## When to Use
Use this skill when you need to:
- Find specific OpenClaw documentation by topic or keyword
- Retrieve the full content of a local documentation page
- Search through documentation for specific information
- Get started with understanding an OpenClaw feature or concept

## How It Works
This skill follows a two-step process:
1. **Discovery Phase**: Use grep to search the local docs for relevant files
2. **Retrieval Phase**: Read the local markdown files directly to extract content

## Quick Reference

| User wants... | Do this |
|---------------|---------|
| Find documentation by keyword | `grep -rn -i "<keyword>" /home/ken/Agents/openclaw/docs/ --include="*.md"` |
| Get overview of all documentation | List directories under `/home/ken/Agents/openclaw/docs/` |
| Search a specific area | grep within that area: `grep -rn -i "<keyword>" /home/ken/Agents/openclaw/docs/concepts/` |
| Retrieve a specific documentation page | `read /home/ken/Agents/openclaw/docs/<path>/<file>.md` |
| Follow the documentation decision tree | Apply the decision tree below |

## Important Rules

1. **Always start with grep search** — Search the local docs to find relevant files before reading them
2. **Verify the path exists** — If a search returns multiple results, examine them to choose the most relevant
3. **Read local files directly** — Use the `read` tool on local markdown files instead of web_fetch
4. **Cite your sources** — When providing documentation content, reference the local file path
5. **Handle errors gracefully** — If grep finds nothing, try alternative search terms or broader directories

## Discovery Phase - Documentation Decision Tree

Use this decision tree to identify what documentation you need:

| If you're asking... | Then check... |
|---------------------|---------------|
| "How do I set up X?" | `docs/concepts/` or `docs/start/` or `docs/install/` |
| "Why isn't X working?" | `docs/gateway/diagnostics.md`, `docs/help/debugging.md`, `docs/gateway/troubleshooting` |
| "How do I configure X?" | `docs/gateway/` or `docs/concepts/` |
| "What is X?" | `docs/concepts/` directory |
| "How do I automate X?" | `docs/automation/` directory |
| "How do I install/deploy?" | `docs/platforms/` or `docs/install/` directories |
| "What tools are available?" | `docs/concepts/agent-workspace.md`, `docs/tools/` |
| "How do skills work?" | `docs/concepts/` and `docs/tools/skills.md` |
| "How do cron jobs work?" | `docs/automation/cron-jobs.md` |
| "How do hooks work?" | `docs/automation/hooks.md` |

### Documentation Directory Structure

The local docs are organized as follows:

| Directory | Contents |
|-----------|----------|
| `docs/concepts/` | Core concepts: agent workspace, memory, sessions, tools, etc. |
| `docs/gateway/` | Gateway configuration: config, tools, channels, plugins, etc. |
| `docs/automation/` | Automation: cron jobs, hooks, taskflow, etc. |
| `docs/tools/` | Tool documentation: exec, browser, skills, etc. |
| `docs/help/` | Help topics: FAQ, debugging, environment, etc. |
| `docs/cli/` | CLI documentation |
| `docs/platforms/` | Platform-specific docs |
| `docs/channels/` | Channel-specific docs |
| `docs/plugins/` | Plugin documentation |
| `docs/nodes/` | Node documentation |
| `docs/reference/` | Reference docs, templates, schemas |
| `docs/web/` | Web UI documentation |

## Retrieval Phase - Local File Reading

Once you have identified the documentation path:

### Basic Usage
```bash
read /home/ken/Agents/openclaw/docs/<directory>/<file>.md
```

### Examples
- Memory documentation: `read /home/ken/Agents/openclaw/docs/concepts/memory.md`
- User model: `read /home/ken/Agents/openclaw/docs/concepts/user-model.md`
- Agent workspace: `read /home/ken/Agents/openclaw/docs/concepts/agent-workspace.md`
- Webhook automation: `read /home/ken/Agents/openclaw/docs/automation/webhook.md`
- Gateway configuration: `read /home/ken/Agents/openclaw/docs/gateway/configuration.md`
- Skills documentation: `read /home/ken/Agents/openclaw/docs/tools/skills.md`

### Search with grep
```bash
# Search all docs for a keyword
grep -rn -i "webhook" /home/ken/Agents/openclaw/docs/ --include="*.md"

# Search in a specific directory
grep -rn -i "thinking" /home/ken/Agents/openclaw/docs/concepts/ --include="*.md"

# Search with context (show lines around match)
grep -rn -C 3 -i "TOOLS.md" /home/ken/Agents/openclaw/docs/ --include="*.md"
```

## Example Interaction

**User**: "How do I configure webhook retries in OpenClaw?"

**Process**:
1. **Decision Tree**: "How do I configure X?" → Check `docs/gateway/` or `docs/concepts/`
2. **Search**: `grep -rn -i "webhook" /home/ken/Agents/openclaw/docs/ --include="*.md"` → finds `docs/automation/cron-jobs.md`, `docs/gateway/configuration.md`, etc.
3. **Read**: Read the relevant files to get the full details
4. **Response**: Provide the retrieved content with citation: "Source: /home/ken/Agents/openclaw/docs/automation/cron-jobs.md"

## Dependencies
- No external dependencies
- Uses the built-in `read` and `grep` tools for local file access
- No network requests needed — all docs are local

## Output Format
Returns the retrieved documentation content in markdown format, preserving the original document structure and formatting.

## Notes
- **Source**: All documentation is sourced from the local checkout at `/home/ken/Agents/openclaw/docs/`
- **Citation**: Always include the local file path when sharing documentation content
- **Updates**: The local docs reflect the OpenClaw version at the time the repository was cloned. To get the latest docs, re-clone or pull the repository.
- **Error Handling**: If a documentation page is not found via grep, verify the path spelling or try alternative search terms

## Version
v2.0.0 — Updated to use local docs checkout instead of web_fetch
