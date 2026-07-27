# text-formatter/

Safely format multi-line text files for shell CLI consumption.

## Problem

Passing multi-line markdown (or any text with `$`, backticks, quotes, backslashes)
as a CLI argument breaks in shell — heredocs mangle content, `$(cat file)` word-splits,
and inline quoting is fragile. This tool escapes only what needs escaping so the
content arrives intact as a single argument.

## Usage

```bash
# Default mode: escape for use inside double-quoted command substitution
some-cli --description "$(format /tmp/desc.md)"

# The double quotes around $(...) are REQUIRED — without them the shell word-splits
# the output and you get the first line only.
```

## Modes

| Flag | What it does | When to use |
|------|-------------|-------------|
| (default) | Escapes `$`, `` ` ``, `\` for `"$(...)"` | Everyday CLI usage — wrap in double quotes |
| `--shlex` | `shlex.quote()` — single-quoted shell word | Writing shell scripts, `eval` contexts |
| `--json` | JSON string (no outer quotes added by tool) | CLIs that parse JSON input |
| `--raw` | No escaping at all | When content is already safe or you're piping |
| `--strip-indent` | Remove common leading whitespace | Template files with cosmetic indentation |

Can be combined: `--strip-indent --json`, etc.

## Escaping details (default mode)

Inside `"$(cmd)"`, the shell preserves spaces, newlines, and tabs literally.
Only three characters break out and need escaping:

- `$` → `\$` (prevents variable expansion)
- `` ` `` → `` \` `` (prevents command substitution)
- `\` → `\\` (prevents escape interpretation)

Double quotes in the content are left alone — they're literal inside the
substitution and don't terminate the outer quotes.

## Deployment

The script is installed system-wide for convenience:

```bash
# Source file (edit this one)
~/.openclaw/workspace/scripts/text-formatter/format.py

# System copy (runs as just "format")
/usr/local/bin/format
```

After editing the source, recopy:

```bash
sudo cp ~/.openclaw/workspace/scripts/text-formatter/format.py /usr/local/bin/format
```

The system copy is just a snapshot — no symlink, so edits don't auto-propagate.
Remember to recopy after any source change.

## Examples

```bash
# Nextcloud Deck card description
node scripts/nextcloud.js cards create \
  --board 12 --stack 58 --title "My Card" \
  --description "$(format /tmp/desc.md)"

# Any CLI that takes a multi-line string
some-tool --message "$(format /tmp/msg.txt)"

# JSON mode for APIs that expect JSON-encoded strings
curl -d "$(format --json /tmp/body.md)" https://api.example.com

# Pipe from stdin
echo "$RAW_TEXT" | format --raw
```

## Testing

```bash
# Verify content arrives as one argument
python3 -c "import sys; print(repr(sys.argv[1]))" "$(format /tmp/test.md)"
```
