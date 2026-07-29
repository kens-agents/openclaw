# Skill Card: Bootstrap 5.3.8 Documentation Reference

## Description

Bootstrap's official docs are written for humans, not agents. There is no agent-specific reference for Bootstrap syntax, so agents often search the web and find outdated examples from older versions or unrelated sources.

This skill gives agents a reliable, version-pinned Bootstrap 5.3.8 reference. It includes the official component, utility, layout, forms, and customization docs, plus the actual Sass variables from the source. When an agent needs to answer questions like "Can I put `mt-2` on an input?" or "What does `navbar-expand-lg` do?", it can look up the authoritative answer here instead of guessing or searching the web.

## Why this skill was created

- Bootstrap and PreactJS have excellent docs, but they are designed for human readers.
- There is no reference source built specifically for agent consumption.
- Agents searching the internet may find older syntax or examples from previous versions.
- This skill ensures the agent uses the correct syntax for Bootstrap 5.3.8.

## Methodology

1. We started with the official source docs directly from the Bootstrap repository.
2. We extracted the docs into agent-friendly JSON (`scripts/bootstrap-reference.json` and `scripts/bootstrap-variables.json`).
3. `SKILL.md` teaches an agent how to find answers to reference questions from that data.

## References

- [Bootstrap 5.3 Docs — Getting Started](https://getbootstrap.com/docs/5.1/getting-started/introduction/)
- [Bootstrap GitHub Repository](https://github.com/twbs/bootstrap)

## Skill Output

- **Output Types:** Guidance, reference lookup, class/variable verification
- **Output Format:** Markdown guidance backed by JSON reference data
- **Side Effects:** None

## License

MIT License — see [LICENSE.txt](LICENSE.txt).
