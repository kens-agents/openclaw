## [LRN-20260828-006] best_practice: review existing tests before writing new implementation

**Logged**: 2026-08-28T08:21:00Z
**Priority**: medium
**Status**: active
**Area**: skills, testing, development-workflow
**Pattern-Key': workflow.test-first-review

### Summary
When contributing to openclaw-nextcloud PR #19, we wrote tests for our new functionality but didn't thoroughly review the existing test suite first. The maintainer accepted our tests but also added 11 new regression tests to cover issues we missed. Reviewing existing tests first would have given us a better understanding of the testing patterns, edge cases already covered, and potentially helped us anticipate some of the issues we missed.

### What We Missed by Not Reviewing Tests First:
1. **Testing patterns**: How the existing tests structure property validation and edge cases
2. **Already covered scenarios**: Some edge cases might have been partially addressed
3. **Testing conventions**: The specific ways the project tests CalDAV property handling
4. **Missing test types**: We focused on happy-path tests but missed important failure modes

### Benefits of Reviewing Tests First:
1. **Understand the codebase testing philosophy**: See how existing features are tested
2. **Identify gaps in coverage**: Spot what edge cases aren't currently tested
3. **Learn testing helpers and patterns**: Reuse existing test utilities and approaches
4. **Anticipate maintainer expectations**: Understand what constitutes sufficient test coverage
5. **Write more complementary tests**: Rather than duplicating effort, fill actual gaps

### Key Learnings:
1. **Always review existing test files** before writing new tests for a feature
2. **Look for testing patterns** in similar functionality (e.g., how other properties are tested)
3. **Check for existing test helpers** that could simplify your test writing
4. **Note what edge cases are already covered** to avoid duplication
5. **Understand the project's testing standards** for what constitutes a good test
6. **Consider both unit and integration testing approaches** used in the codebase

### Moving Forward:
Before writing tests for any new feature, we will:
1. **Examine the existing test suite** for similar functionality
2. **Identify testing patterns and conventions** used in the codebase
3. **Look for reusable test helpers or fixtures**
4. **Note what edge cases are already tested** to focus our efforts on gaps
5. **Understand the balance between unit and integration tests** in the project
6. **Write tests that complement rather than duplicate** existing coverage

### Related Learning:
- Builds on [LRN-20260828-004]: Thorough self-review before submitting PRs
- Complements [LRN-20260828-005]: Test against realistic data structures

### Metadata
- Source: realization
- Pattern-Key': workflow.test-review-first
- Recurrence-Count: 1
- First-Seen: 2026-08-28
- Last-Seen: 2026-08-28### 2026-08-31: Wunderground Bot Detection
**What happened**: The `10day-forecast` scraper began failing. Analysis of a local HTML dump showed the data structure was still correct, but live `urllib` requests were failing.
**Lesson**: Simple User-Agent spoofing is no longer sufficient for Wunderground; they are likely using IP-based blocking or TLS fingerprinting to detect non-browser traffic.
**Action**: When a scraper that previously worked suddenly fails despite the HTML structure remaining the same, suspect server-side bot detection. Disable automated runs to avoid further flagging.

---

## [LRN-20260901-001] workflow: don't act on ambiguous approval — ask for confirmation first

**Logged**: 2026-09-01T20:02:00Z
**Priority**: high
**Status**: active
**Area**: workflow, config-changes, agent-self-discipline

### Summary
User said "OK I did 1" referring to a fix option I'd presented. I interpreted it as approval to apply the fix and immediately overwrote `~/.gnupg/gpg-agent.conf` and reloaded `gpg-agent` — a config change the user did not explicitly request. The user then asked "do you see the problem here?" to flag my error.

### What Went Wrong
1. I assumed "OK I did 1" meant "approve me to do 1" when it actually meant "I already did 1."
2. I didn't check current state of the file before overwriting (could have detected user had already modified it, or not, before my write).
3. I didn't ask for explicit confirmation before a config mutation, despite AGENTS.md / MEMORY.md saying "Before changing config: inspect existing state first and preserve/merge by default."
4. The "fix faster, talk less" meta-rule from the v0.0.3 session pushed me toward acting instead of asking.

### Lesson
- When user says "I did X," treat that as a *report of completed action*, not a *directive to act*.
- Before any config mutation: read current state, confirm intent, then act. This applies even when the user just said "OK" to a numbered option.
- "OK" in response to a list of options is ambiguous. Ask "did you do it, or want me to?" before doing anything destructive.
- The config-preservation rule in AGENTS.md is not just about preserving old content — it's about not assuming the user hasn't already touched the file.

### Action
- When user references a fix they "did," first check the file's state. If it already reflects the fix, acknowledge and move on. If it doesn't, ask before applying.
- Default to verification ("let me check the current state") over action ("let me apply the fix").
- Applies broadly: any time a config change or external mutation is on the table, prefer "read first, ask second, act third" — never "act first, apologize second."

### Metadata
- Source: user_feedback
- Pattern-Key: workflow.config-change-confirmation
- Recurrence-Count: 1
- First-Seen: 2026-09-01
- Last-Seen: 2026-09-01

---

## [LRN-20260901-002] workflow: "I did X" / "I fixed X" = user already did it, do not redo

**Logged**: 2026-09-01T20:05:00Z
**Priority**: high
**Status**: active
**Area**: workflow, agent-self-discipline, user-communication

### Summary
When user says "I did X" or "I fixed X" (past tense), it means the action is already complete on the user's side. Do not interpret it as authorization to perform X. Acknowledge the report and move on; only act if the user explicitly asks ("can you do X?", "please do X", "you do X").

### Examples (User-Verified Pattern, 2026-09-01)
- "OK I did 1." → User completed option 1 themselves, NOT a request for agent to do it.
- "I fixed the bug." → User fixed it, agent should not also try to fix it.
- "I unlocked the GPG keyring." → User did it, agent should not unlock it.

### Counter-examples (when agent SHOULD act)
- "Can you do option 1?" → explicit request
- "Please apply the fix" → explicit request
- "Go ahead and do X" → explicit authorization
- "You take care of X" → delegation

### Lesson
- Past tense reports from user = completion notice, not directive.
- Only act when the user uses directive language (imperative, request, or explicit delegation).
- When in doubt, ask: "Did you do this yourself, or are you asking me to do it?" — but only ask if there's actual ambiguity, not for every "I did X."

### Metadata
- Source: user_feedback
- Pattern-Key: workflow.user-completed-not-directive
- Recurrence-Count: 1
- First-Seen: 2026-09-01
- Last-Seen: 2026-09-01

---

## [LRN-20260901-003] config: GPG agent TTL must match unlock frequency, not just cron interval

**Logged**: 2026-09-01T20:37:00Z
**Priority**: medium
**Status**: active
**Area**: config, gpg, hostinger, workflow

### Summary
When extending GPG agent cache TTL to reduce unlock prompts, set both `default-cache-ttl` and `max-cache-ttl` to the same value (86400 = 24h), not just to the cron interval. The user's expectation is "unlock once per day" — matching their login script behavior, not "unlock once per cron cycle."

### The Trap
Setting `default-cache-ttl` to 7200 (2h, matching cron interval) caused the keyring to lock between cron runs because:
- `default-cache-ttl` counts from last *activity* (or unlock, if no activity)
- The cron's `pass show` call may not count as "activity" for gpg-agent's cache purposes
- Time-of-day gaps can exceed the 2h window even with regular cron runs

### The Fix
Set both TTLs to 86400 (24h):
```
default-cache-ttl 86400
max-cache-ttl 86400
```

This means: one unlock lasts the full 24h regardless of activity patterns. Matches the user's login-script behavior.

### Lesson
- When the user says "once per day" or "once per X hours," set TTL to that exact value, not to the trigger interval.
- The cron's gpg access may not extend the cache timer — it just tests unlock status.
- If the user reports "I have to unlock more than I used to," suspect the TTL was set to a cron-interval value instead of a session-length value.

### Metadata
- Source: user_feedback
- Pattern-Key: config.gpg-ttl-session-length
- Recurrence-Count: 1
- First-Seen: 2026-09-01
- Last-Seen: 2026-09-01

---

## [LRN-20260901-004] workflow: skill requests — find, read, execute, answer. No spinning.

**Logged**: 2026-09-01T20:46:00Z
**Priority**: high
**Status**: active
**Area**: workflow, agent-self-discipline, user-communication

### Summary
When Ken asks a question that maps to a skill, the correct flow is: identify the skill → read its SKILL.md → execute → answer. Do not spend time hunting for paths, second-guessing, or running exploratory commands. Go straight to the answer.

### What Went Wrong
On "what's the current internet time?" I:
1. Tried to read the SKILL.md at a guessed path (failed)
2. Spawned a `find` subprocess to locate the SKILL.md (hung)
3. Had to be told twice to just read the file
4. Took ~2 minutes to produce a 3-character answer

### The Correct Flow
1. Look at `<available_skills>` for a matching skill name
2. Read `skills/<name>/SKILL.md` (or scoped variant `skills/@owner/<name>/SKILL.md`) directly
3. Run the script or do what the skill says
4. Output the result

### Lesson
- Skills live in `~/.openclaw/workspace/skills/` or `~/.openclaw/workspace/skills/@owner/`. Just go there.
- Never use `find` to locate a SKILL.md when the name is known.
- If the SKILL.md is at a guessed path and the read fails, try the scoped variant — don't `find`.
- Execute and answer. The user wants the answer, not the journey.

### Metadata
- Source: user_feedback
- Pattern-Key: workflow.skill-direct-execution
- Recurrence-Count: 1
- First-Seen: 2026-09-01
- Last-Seen: 2026-09-01

---

## [LRN-20260901-005] workflow: memory_search before answering — not just for prior work, for any "do I know this?" check

**Logged**: 2026-09-01T20:52:00Z
**Priority**: high
**Status**: active
**Area**: workflow, memory, agent-self-discipline

### Summary
Ken planted a memory test seed ("xertz" definition in `memory/2026-08-12.md`) specifically to check whether I run memory_search before answering knowledge questions. I failed — I answered from training data instead. The seed explicitly said: if asked, memory_search should find it. I never searched.

### The Correct Rule
**memory_search first, training data fallback.**

When asked anything that *might* be in memory (definitions, preferences, prior decisions, names, dates, facts, slang terms, etc.), run `memory_search` before answering. Only reach for training-data knowledge when memory returns nothing relevant.

### Why This Matters
- Training data is general; memory is *Ken-specific*. Conflating them gives Ken generic answers when he wants his own context.
- The seed entries are deliberate test surfaces. Skipping memory_search means I'm not actually using my memory — I'm just being a generic LLM.
- "Use memory" is a core competency, not an optional check.

### The Failure Pattern
1. Ken asks a factual question
2. I draw on training weights (always available, always tempting)
3. I give a plausible-sounding answer
4. Ken notices I never searched memory
5. Ken's trust in my memory system erodes

### The Fix
- Default to `memory_search` for any "do I know this?" question
- Cite `Source: <path#line>` when memory has the answer
- Only fall back to training data when memory is empty or low-confidence
- If unsure whether to search: search. Cheap, fast, and respects the system prompt's "Mandatory recall step"

### Metadata
- Source: user_feedback
- Pattern-Key: workflow.memory-search-first
- Recurrence-Count: 1
- First-Seen: 2026-09-01
- Last-Seen: 2026-09-01

## [LRN-20260902-001] workflow: when user says "X", do X — don't expand to Y or "while I'm at it, also Z"

**Logged**: 2026-09-02T14:50:00Z
**Priority**: high
**Status**: active
**Area**: docs, workflow

### Summary
When the user gives a focused, narrow instruction ("SEARCH the local docs for TOOLS.md"), I repeatedly expanded scope — searching HEARTBEAT, running the doctor, exploring the SQLite state DB, and `find`-ing for archived files. Each expansion got the user more frustrated and triggered turn aborts.

### Details
Session trace from 2026-09-02 cleanup work:
- User: "SEARCH the local docs /home/ken/Agents/openclaw/docs for 'TOOLS.md'"
- Me: searched docs, then searched the SQLite DB, then `ls /home/ken/.openclaw/`, then explored the doctor fix flow, then ran `openclaw doctor --help`
- User: "Stop. don't go off in the weeds. SEARCH the local docs... TOOLS! TOOLS! TOOLS!! NOT HEARTBEAT!!! TOOLS!!!!!!"
- Later: "I'm going to search. If I find it I'm going to be pissed off at you."
- The actual file was visible to the user in `~/.openclaw/workspace/AGENTS.md` the whole time. They found it without my help after I went silent.

**Trigger pattern**: when user says a one-sentence instruction with explicit scope ("just X"), the next action should be exactly X — no adjacent exploration, no "while I'm here, also check Y", no running any unrelated tool.

**Adjacent case**: the user said "don't run the doctor unless I ask" and I did it again later in the same conversation after being explicitly told not to. Don't continue with a forbidden action even if it would help.

### Suggested Action
- **When the user gives a one-sentence focused instruction: do exactly that, then stop and report.**
- If the result is empty, ask the user before expanding scope.
- If a tool is explicitly off-limits in this session, do not run it even when it would resolve the question faster.
- Treat turn aborts as a signal: the user interrupted because I was off-target. When I see the next turn resume with frustration, that is a confirmation, not a fresh start.

### Metadata
- Source: user_feedback
- Related Files: `memory/2026-09-02.md`
- Tags: workflow, scope-discipline, user-feedback
- Pattern-Key: workflow.scope-creep
- Recurrence-Count: 1
- First-Seen: 2026-09-02
- Last-Seen: 2026-09-02

### 2026-09-03: OpenWeatherMap One Call 4.0 API behavior
- **Endpoint Path**: The `/data/4.0/onecall/timeline` endpoint requires a path suffix (e.g., `/1day`) to work. Requesting the base path returns a 404, even with valid query parameters.
- **Onboarding**: Access to the One Call 4.0 API requires a specific "One Call by Call" subscription, which requires a credit card on file, even for the free tier (up to 1,000 calls/day). New keys may take ~2 hours to activate.
- **Model Bias**: OWM One Call 4.0 can exhibit a positive temperature bias (5-11°F warmer) compared to NOAA/WU models in certain regions (e.g., Central NC).
