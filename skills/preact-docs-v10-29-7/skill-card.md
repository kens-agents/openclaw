# Skill Card: Preact v10.29.7 Documentation Reference

## Description

Preact's official docs are written for humans, not agents. There is no agent-specific reference for Preact syntax, hooks, and API behavior, so agents often search the web and find outdated examples from older versions or unrelated sources.

This skill gives agents a reliable, version-pinned Preact v10.29.7 reference. It includes the official API reference, hooks, components, context, forms, and React-compatibility docs. When an agent needs to answer questions like "How does `useState()` work in Preact?" or "What's the difference between `preact` and `preact/compat`?", it can look up the authoritative answer here instead of guessing or searching the web.

## Why this skill was created

- Bootstrap and PreactJS have excellent docs, but they are designed for human readers.
- There is no reference source built specifically for agent consumption.
- Agents searching the internet may find older syntax or examples from previous versions.
- This skill ensures the agent uses the correct syntax for Preact v10.29.7.

## Methodology

1. We started with the official source docs directly from the Preact repository.
2. We extracted the docs into agent-friendly JSON (`scripts/preact-reference.json`).
3. `SKILL.md` teaches an agent how to find answers to reference questions from that data.

## References

- [Preact v10 Docs — Getting Started](https://preactjs.com/guide/v10/getting-started/)
- [Preact GitHub Repository](https://github.com/preactjs/preact)

## Skill Output

- **Output Types:** Guidance, reference lookup, API/hook verification
- **Output Format:** Markdown guidance backed by JSON reference data
- **Side Effects:** None

## License

MIT License — see [LICENSE.txt](LICENSE.txt).
