#!/usr/bin/env python3
"""text-formatter - safely format multi-line text for shell CLI consumption.

Reads a file (or stdin) and outputs text escaped so it can be safely used as a
single shell argument when wrapped in double quotes:

    node scripts/nextcloud.js cards create \
        --board 12 --stack 58 --title "My Card" \
        --description "$(text-formatter /tmp/desc.md)"

Inside "$(...)" the shell preserves spaces, newlines, and tabs literally.
This tool escapes only the characters that would otherwise break out of the
quoted context: dollars, backticks, and backslashes.

Usage:
    text-formatter <file>
    cat <file> | text-formatter
    text-formatter --shlex <file>
    text-formatter --json <file>
    text-formatter --raw <file>

Modes:
    --double-quotes (default): escape text for use inside "$(...)"
    --shlex: output a shlex-quoted string (for use in shell scripts or eval)
    --json: output a JSON string
    --raw: print text as-is
    --strip-indent: remove common leading whitespace first
"""

import argparse
import json
import shlex
import sys
from pathlib import Path


def _read_input(path_or_stream) -> str:
    if path_or_stream is None:
        return sys.stdin.read()
    if isinstance(path_or_stream, str):
        return Path(path_or_stream).read_text(encoding="utf-8")
    return path_or_stream.read()


def _strip_common_indent(text: str) -> str:
    """Remove common leading whitespace while preserving relative indentation."""
    lines = text.splitlines()
    if not lines:
        return text

    leading_counts = [
        len(line) - len(line.lstrip(" "))
        for line in lines
        if line.strip()
    ]
    if not leading_counts:
        return text

    min_indent = min(leading_counts)
    if min_indent == 0:
        return text

    stripped = [line[min_indent:] if line else line for line in lines]
    return "\n".join(stripped)


def _escape_for_double_quotes(text: str) -> str:
    r"""Escape characters that are special inside a double-quoted shell string.

    Inside "$(...)" the shell preserves spaces, newlines, and tabs literally.
    Only these characters need escaping inside the substitution output:
        $  -> \$
        `  -> \`
        \  -> \
    """
    # Backslash first so the backslashes we add below are not doubled.
    text = text.replace("\\", "\\\\")
    text = text.replace("$", "\\$")
    text = text.replace("`", "\\`")
    return text


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Format multi-line text for safe shell CLI consumption."
    )
    parser.add_argument("input", nargs="?", help="Input file (default: stdin)")
    parser.add_argument(
        "--double-quotes",
        action="store_true",
        default=True,
        help="Escape text for use inside double quotes (default)",
    )
    parser.add_argument(
        "--shlex", action="store_true", help="Output shlex-quoted string"
    )
    parser.add_argument(
        "--json", action="store_true", help="Output JSON-escaped string"
    )
    parser.add_argument(
        "--raw", action="store_true", help="Print text as-is without escaping"
    )
    parser.add_argument(
        "--strip-indent",
        action="store_true",
        help="Remove common leading whitespace before escaping",
    )
    args = parser.parse_args()

    content = _read_input(args.input)

    if args.strip_indent:
        content = _strip_common_indent(content)

    # Mode selection: exactly one output format. shlex/json/raw override the default.
    if args.shlex:
        result = shlex.quote(content)
    elif args.json:
        result = json.dumps(content)
    elif args.raw:
        result = content
    else:
        result = _escape_for_double_quotes(content)

    sys.stdout.write(result)
    return 0


if __name__ == "__main__":
    sys.exit(main())
