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
