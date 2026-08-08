---
name: "search-clawdocs"
description: "Unified OpenClaw documentation retrieval skill that combines clawddocs discovery with web_fetch retrieval for efficient documentation lookup"
---

# Search ClawDocs Skill

## Purpose
Provides a unified workflow for finding and retrieving OpenClaw documentation by combining the discovery capabilities of the clawddocs skill with the content retrieval power of web_fetch.

## When to Use
Use this skill when you need to:
- Find specific OpenClaw documentation by topic or keyword
- Retrieve the full content of a documentation page  
- Search through documentation for specific information
- Get started with understanding a Clawdbot feature or concept

## How It Works
This skill follows a two-step process:
1. **Discovery Phase**: Use clawddocs helper scripts (sitemap.sh, search.sh) to find the correct documentation path
2. **Retrieval Phase**: Use web_fetch to fetch and extract the actual content from docs.clawd.bot

## Workflow

### Quick Reference

| User wants... | Do this |
|---------------|---------|
| Find documentation by keyword | Run `./scripts/search.sh <keyword>` then fetch results |
| Get overview of all documentation | Run `./scripts/sitemap.sh` |
| See recently updated documentation | Run `./scripts/recent.sh <days>` |
| Retrieve a specific documentation page | Use `web_fetch --url "https://docs.openclaw.ai/concepts/<path>"` |
| Follow the documentation decision tree | Apply the clawddocs decision tree logic |

## Important Rules

1. **Always start with discovery** - Use clawddocs scripts to find the correct documentation path before attempting retrieval
2. **Verify the path exists** - If a search returns multiple results, examine them to choose the most relevant
3. **Use web_fetch for retrieval** - Always fetch content via web_fetch rather than trying to parse scripts output
4. **Cite your sources** - When providing documentation content, always reference the original URL
5. **Handle errors gracefully** - If web_fetch fails, suggest verifying the URL or trying alternative search terms

## Discovery Phase - Clawddocs Decision Tree

Use this decision tree to identify what documentation you need:

| If you're asking... | Then check... |
|---------------------|---------------|
| "How do I set up X?" | `providers/` or `start/` directories |
| "Why isn't X working?" | Troubleshooting sections (`debugging`, `gateway/troubleshooting`, `providers/troubleshooting`, `tools/browser-linux-troubleshooting`) |
| "How do I configure X?" | `gateway/` or `concepts/` directories |
| "What is X?" | `concepts/` directory |
| "How do I automate X?" | `automation/` directory |
| "How do I install/deploy?" | `install/` or `platforms/` directories |

### Discovery Scripts
Once you know where to look, use these scripts:
- `./scripts/sitemap.sh` - Show all docs by category
- `./scripts/search.sh <keyword>` - Find docs by keyword
- `./scripts/recent.sh <days>` - Docs updated in last N days

## Retrieval Phase - Web Fetch Usage

Once you have identified the documentation path from the discovery phase:

### Basic Usage
```bash
web_fetch --url "https://docs.openclaw.ai/concepts/<documentation-path>"
```

### Examples
- Memory documentation: `web_fetch --url "https://docs.openclaw.ai/concepts/memory"`
- User model: `web_fetch --url "https://docs.openclaw.ai/concepts/user-model"`
- Agent workspace: `web_fetch --url "https://docs.openclaw.ai/concepts/agent-workspace"`
- Webhook automation: `web_fetch --url "https://docs.openclaw.ai/concepts/automation/webhook"`

### Options
- `--extractMode markdown` (default) - Extract as markdown
- `--extractMode text` - Extract as plain text
- Default behavior is usually sufficient for documentation

## Example Interaction

**User**: "How do I configure webhook retries in OpenClaw?"

**Process**:
1. **Decision Tree**: "How do I configure X?" → Check `gateway/` or `concepts/`
2. **Search**: Run `./scripts/search.sh webhook` → finds `automation/webhook` 
3. **Retrieval**: Run `web_fetch --url "https://docs.openclaw.ai/concepts/automation/webhook"`
4. **Response**: Provide the retrieved content with citation: "Source: https://docs.openclaw.ai/concepts/automation/webhook"

## Dependencies
- Requires the `clawddocs` skill to be installed (provides discovery scripts)
- Uses the built-in `web_fetch` tool for content retrieval
- No additional binaries, environment variables, or external dependencies needed

## Output Format
Returns the retrieved documentation content in markdown format, preserving the original document structure and formatting.

## Notes
- **Complementary Skill**: This skill enhances but does not replace `clawddocs` - you may still use clawddocs directly for discovery-only tasks
- **Advanced Option**: For complex semantic searches, consider using the full-text index if available (requires installing `qmd` and running `./scripts/build-index.sh`)
- **Citation Required**: Always include the source URL when sharing documentation content retrieved with this skill
- **Error Handling**: If a documentation page is not found (404), verify the path spelling or try alternative search terms

## Version
v1.0.0
