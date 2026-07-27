# format — Shell-Safe Text Formatting

The `format` command (installed at `/usr/local/bin/format`) solves the problem
of passing multi-line markdown or other text as a single CLI argument without
shell quoting breaking the content.

## Source

- **Source file:** `~/.openclaw/workspace/scripts/text-formatter/format.py`
- **System install:** `/usr/local/bin/format` (manual copy, not symlinked)
- **After editing source:** `sudo cp scripts/text-formatter/format.py /usr/local/bin/format`
- **Full docs:** `scripts/text-formatter/README.md`

## Why it exists

Shell quoting is fragile for multi-line content. Heredocs mangle special
characters, `$(cat file)` word-splits on newlines, and inline quoting collapses
when the content contains `$`, backticks, quotes, or backslashes. This is
especially painful when creating Nextcloud Deck cards with markdown descriptions.

## The pattern

```bash
# ALWAYS wrap in double quotes — without them the shell word-splits the output
some-cli --description "$(format /tmp/desc.md)"
```

Inside `"$(...)"`, the shell preserves spaces, newlines, and tabs literally.
`format` only escapes the three characters that break out: `$`, `` ` ``, and `\`.

## Quick mode reference

| Flag | Use case |
|------|----------|
| (default) | Everyday: `"$(format file.md)"` |
| `--json` | CLIs expecting JSON-encoded strings |
| `--raw` | Content is already safe, or piping |
| `--shlex` | Writing shell scripts (not `$(...)`) |
| `--strip-indent` | Remove common leading whitespace first |

## Typical workflow

1. Write your markdown description to a temp file (`write` tool or editor)
2. Pass it through `format` in the CLI command
3. Clean up the temp file when done

---

*See `scripts/text-formatter/README.md` for full documentation including
escaping details, examples, and testing instructions.*
