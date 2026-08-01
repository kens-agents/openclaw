## Description: <br>
Get the current Swatch Internet Time in beats (@000-@999). <br>

This skill is ready for commercial/non-commercial use. <br>

## Publisher: <br>
[kens-agents](https://clawhub.ai/user/kens-agents) <br>

### License/Terms of Use: <br>
MIT-0 <br>


## Use Case: <br>
External users and agents use this skill to answer Swatch Internet Time requests with a zero-padded beat value. It is suited for lightweight time-format conversion, including optional local-time-to-beat calculations when a location is supplied. <br>

### Deployment Geography for Use: <br>
Global <br>

## Known Risks and Mitigations: <br>
Risk: The skill intentionally returns only the beat value, which can be too terse when a user expects local clock-time context. <br>
Mitigation: Use it for Swatch beat-time requests and ask a separate conversion question when local time context is needed. <br>
Risk: Location-based conversion depends on resolving the intended location to the correct IANA timezone. <br>
Mitigation: Confirm ambiguous locations before converting local timestamps to Swatch beats. <br>


## Reference(s): <br>
- [Swatch Internet Time Specification](https://www.swatch.com/en-us/internet-time) <br>
- [Swatch Reference Implementation](https://github.com/swatchtime/sample-code/blob/main/python/get_swatch_time.py) <br>


## Skill Output: <br>
**Output Type(s):** [Text, Markdown] <br>
**Output Format:** [Markdown-formatted beat string, such as **@483**] <br>
**Output Parameters:** [1D] <br>
**Other Properties Related to Output:** [Three-digit, zero-padded Swatch beat value only; no explanatory text.] <br>

## Skill Version(s): <br>
1.0.0 (source: server release metadata; artifact frontmatter version is 0.1.0) <br>

## Ethical Considerations: <br>
Users should evaluate whether this skill is appropriate for their environment, review any generated or modified files before relying on them, and apply their organization's safety, security, and compliance requirements before deployment. <br>
