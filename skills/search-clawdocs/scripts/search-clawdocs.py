#!/usr/bin/env python3
"""
search-clawdocs.py
Search the official OpenClaw documentation in /home/ken/Agents/openclaw/docs/
for technical reference and guidance.
"""

import os
import re
import sys
from pathlib import Path

def search_docs(query, docs_root="/home/ken/Agents/openclaw/docs/"):
    """
    Search for query in all .md files under docs_root.
    Yields tuples of (file_path, line_number, line, context_snippet).
    """
    query_re = re.compile(query, re.IGNORECASE)
    docs_path = Path(docs_root)

    if not docs_path.exists() or not docs_path.is_dir():
        print(f"Error: Documentation root not found: {docs_root}", file=sys.stderr)
        return

    for file_path in docs_path.rglob("*.md"):
        try:
            with open(file_path, "r", encoding="utf-8") as f:
                lines = f.readlines()
        except (UnicodeDecodeError, PermissionError, OSError) as e:
            # Skip files that can't be read as UTF-8 or are inaccessible
            continue

        for i, line in enumerate(lines, start=1):  # 1-based line numbers
            line_stripped = line.rstrip('\n')
            match_obj = query_re.search(line_stripped)
            if match_obj:
                match_pos = match_obj.start()
                # Extract context: 50 chars before and after the match
                start = max(0, match_pos - 50)
                end = min(len(line_stripped), match_pos + len(query) + 50)
                context = line_stripped[start:end]
                # Replace the match with highlighted version for clarity
                highlighted = re.sub(
                    re.escape(query),
                    f"**{query}**",
                    context,
                    flags=re.IGNORECASE
                )
                yield (
                    str(file_path.relative_to(docs_path)),
                    i,
                    line_stripped,
                    highlighted
                )

def main():
    if len(sys.argv) < 2:
        print("Usage: search-clawdocs.py <query> [--path <subdir>]")
        print("  <query>: The keyword or phrase to search for")
        print("  --path <subdir>: Optional subdirectory to limit search (e.g., reference/)")
        sys.exit(1)

    query = sys.argv[1]
    docs_root = "/home/ken/Agents/openclaw/docs/"
    path_filter = None

    # Handle optional --path argument
    if len(sys.argv) >= 4 and sys.argv[2] == "--path":
        path_filter = sys.argv[3]
        docs_root = os.path.join("/home/ken/Agents/openclaw/docs/", path_filter)
        if not os.path.exists(docs_root):
            print(f"Error: Path not found: {docs_root}", file=sys.stderr)
            sys.exit(1)

    matches = list(search_docs(query, docs_root))

    if not matches:
        print(f"No matches found for '{query}' in {docs_root}.")
        return

    # Group matches by file for cleaner output
    from collections import defaultdict
    matches_by_file = defaultdict(list)
    for file_path, line_num, line, context in matches:
        matches_by_file[file_path].append((line_num, line, context))

    print(f"Found {len(matches)} matches in {len(matches_by_file)} file(s):\n")
    for file_path in sorted(matches_by_file.keys()):
        print(f"📄 {file_path}")
        for line_num, line, context in sorted(matches_by_file[file_path]):
            print(f"  {line_num:4d}: {context}")
        print()

if __name__ == "__main__":
    main()
