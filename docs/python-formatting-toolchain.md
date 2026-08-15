# Python Formatting Toolchain

Global Python formatting/linting tools installed via `uv tool install`:

## `black` — Opinionated formatter
- Like Prettier for Python
- Zero-config, deterministic

## `ruff` — Fast linter
- Rust-based, replaces flake8/isort/pyupgrade
- Auto-fixes many issues

## `libcst` (future) — Concrete Syntax Tree editor
- For semantic edits that preserve formatting/comments
- Install: `uv tool install libcst`

## Shared configuration
- Located at: `~/.openclaw/workspace/pyproject.toml`
- Settings: line-length=88, Python 3.13, ruff select=["E","F","I","UP","B","C4","SIM","PTH"]

## Workflow for patch failures / surgical edits
1. If `apply_patch` fails on a Python file → run `black <file>` first to normalize indentation
2. For surgical edits (add to list, rename function) → use `libcst` script instead of `apply_patch` or full rewrite
3. For new skills → copy `[tool.black]` / `[tool.ruff]` sections from workspace `pyproject.toml`

## History
- One-time normalization done 2026-08-09: 13 files reformatted (commit `82fe736`), 44 issues auto-fixed by ruff.