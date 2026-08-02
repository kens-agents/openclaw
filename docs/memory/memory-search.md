# Memory Search

OpenClaw uses a local embedding model for semantic search across MEMORY.md, memory/*.md daily notes, and indexed session transcripts.

## How It Works

- **Model:** `nomic-embed-text-v1.5.Q5_K_M.gguf` via `node-llama-cpp`
- **No external API key required**
- **Fallback:** `grep` and `read` on files work when semantic search is unavailable

## Rebuilding the Index

If the index becomes incompatible after a model/provider change:

```bash
openclaw memory status --index --agent main
```

For a full rebuild from scratch (e.g., switching embedding models or
quantization):

```bash
openclaw memory index --force
```

A refresh (same model, just updating) is fast — seconds. A full
rebuild takes longer.

### CLI Search

```bash
openclaw memory search "query"
```

Searches memory from the command line using the local embedding model.

## When to Use

Use `memory_search` before answering questions about prior work, decisions, dates, people, preferences, or todos.

## Notes

- Previous index was built with `ollama/gemma4:cloud` and broke when the chat model switched. Rebuilt successfully on 2026-07-26.
- Memory search is unavailable in shared contexts (Discord, group chats).
