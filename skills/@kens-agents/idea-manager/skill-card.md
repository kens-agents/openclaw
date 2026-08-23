## Description:

Manages structured entries in IDEAS.md with validation, drift prevention, reporting, and JSON or Markdown workflows.

This skill is ready for commercial/non-commercial use.

## Publisher:

[kens-agents](https://clawhub.ai/user/kens-agents)

### License/Terms of Use:

MIT-0

## Use Case:

Developers and agent users use this skill to maintain workspace idea records, search and report on tracked ideas, and make validated updates to IDEAS.md without manual format drift.

### Deployment Geography for Use:

Global

## Known Risks and Mitigations:

Risk: Delete and archive commands can rewrite or remove local IDEAS.md entries.

Mitigation: Review affected entries first and keep a backup before running delete or archive operations.

Risk: Archive reindexing can change idea IDs that other notes or links may reference.

Mitigation: Check external references to idea IDs before archiving and review the printed ID mapping afterward.

Risk: The --decision option can persist an additional memory note during deletion.

Mitigation: Use --decision only with content appropriate for persistent workspace notes.

## Reference(s):

- [ClawHub skill page](https://clawhub.ai/kens-agents/skills/idea-manager)
- [ClawHub publisher profile](https://clawhub.ai/user/kens-agents)

## Skill Output:

**Output Type(s):** [Shell commands, Markdown, JSON, Files, Guidance]

**Output Format:** [Markdown reports, JSON output, shell command guidance, and IDEAS.md file updates]

**Output Parameters:** [1D]

**Other Properties Related to Output:** [Can create IDEAS.md on first run, write backup files, archive completed entries, and update related idea IDs during archive reindexing.]

## Skill Version(s):

1.0.0 (source: frontmatter and server release evidence)

## Ethical Considerations:

Users should evaluate whether this skill is appropriate for their environment, review any generated or modified files before relying on them, and apply their organization's safety, security, and compliance requirements before deployment.
