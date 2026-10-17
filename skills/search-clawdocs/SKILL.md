---
name: search-clawdocs
description: Search the official OpenClaw documentation for technical reference and guidance. Use when someone asks to "Search the openclaw docs for...", "Find in openclaw docs...", "Look up in the openclaw documentation...", "Search docs for...", "Where in the docs is information about...", "How do I..." when referring to documentation, "Show me the part of the docs that talks about...", "Find documentation on...", or discusses OpenClaw documentation, technical reference, workspace guides, API references, or templates.
version: 1.0.0
metadata: {"clawdbot":{"emoji":"🔍","requires":{"bins":["python3"],"env":[]},"primaryEnv":""}}
---

# Search-Clawdocs

Search the official OpenClaw documentation in `/home/ken/Agents/openclaw/docs/` for technical reference and guidance. Use this skill to quickly locate information about OpenClaw features, configuration, workflows, and best practices by searching Markdown documentation files for keywords or phrases.

## Quick Reference

| User wants... | Do this |
|---------------|---------|
| Search the openclaw docs for a keyword or phrase | Use `search-clawdocs search "<query>"` to find all matching .md files and return snippets with context |
| Search for a term and see where it appears | Use `search-clawdocs search "<query>"` to get a list of matching files with match counts and line numbers |
| Find documentation on a specific topic (e.g., memory, heartbeat, backup) | Use `search-clawdocs search "<topic>"` to locate all relevant files and sections |
| Look up how to perform a task (e.g., disable heartbeat, create a skill) | Use `search-clawdocs search "<task>"` to find procedural guidance in the docs |
| Search only in a specific section (e.g., reference/, templates/) | Use `search-clawdocs search "<query>" --path reference/` to limit search to a subdirectory |
| Get help or usage information for the skill | Use `search-clawdocs --help` to display this reference |
| View the skill version | Use `search-clawdocs --version` to see the current version |


## Important Rules

1. **Always search within `/home/ken/Agents/openclaw/docs/`** — the skill is scoped to the official OpenClaw documentation only.
2. **Ignore non-English files** — if a file is detected as non-English (via encoding or content heuristics), skip it to avoid irrelevant results.
3. **Respect frontmatter** — when searching Markdown files with YAML frontmatter, the search includes the entire file unless otherwise specified; users should be aware that metadata like `title:` or `summary:` may appear in results.
4. **Return useful context** — for each match, include the file path, line number, and a short snippet of surrounding text to help the user assess relevance.
5. **Do not modify the documentation** — the skill is read-only; it does not alter, add, or delete any files in the docs directory.


## Workflow Modes

### Mode 1: Search the documentation

#### Step 1: Receive a search query from the user
- The user provides a keyword or phrase to search for (e.g., `"memory"`, `"how do I disable heartbeat"`)

#### Step 2: Traverse the documentation directory
- Use `os.walk()` to recursively scan `/home/ken/Agents/openclaw/docs/` for all `.md` files
- For each file, check if it is a text file and likely English (optional: use `file` or `chardet` to detect encoding and skip binary or non-English files)

#### Step 3: Search each file for the query
- For each `.md` file, read the content as UTF-8 text
- Use case-insensitive regular expression search (`re.IGNORECASE`) to find all matches of the query
- For each match, record:
  - The file path (relative to `/home/ken/Agents/openclaw/docs/`)
  - The line number (1-based)
  - The matching line
  - A snippet of text before and after the match (e.g., 50 characters on each side) for context

#### Step 4: Return the results
- If no matches are found, return a message indicating no results were found
- If matches are found, return a list of results sorted by file path and line number
- For each result, display:
  - The file path
  - The line number
  - The matching line (highlighted if possible)
  - A context snippet (e.g., `... [50 chars before] MATCH [50 chars after] ...`)
- Optionally, show a summary: total matches, number of files with matches


## Gotchas

1. **Files with unusual encoding** — if a file is not UTF-8 (e.g., UTF-16 or Latin-1), the search may fail or return garbled text.  
   → Fix: Use `chardet` or `file` to detect encoding, or fall back to Latin-1 with error handling.

2. **Very large files** — reading extremely large `.md` files into memory could cause performance issues.  
   → Fix: Read files line by line or in chunks if needed (though docs are unlikely to be huge).

3. **False positives in frontmatter or code blocks** — the search may match inside YAML frontmatter (`title:`) or inside code blocks (```...```), which may not be the user’s intent.  
   → Fix: (Optional) Allow users to exclude frontmatter or code blocks via a flag like `--exclude-frontmatter` or `--exclude-code`.

4. **No matches found** — the user may think the skill is broken if no results appear.  
   → Fix: Always return a clear message like `"No matches found for '<query>' in /home/ken/Agents/openclaw/docs/."`

5. **Case sensitivity** — users may expect case-insensitive search by default.  
   → Fix: Use case-insensitive search (`re.IGNORECASE`) unless an exact-match flag is provided.


## Further Reading

None.

