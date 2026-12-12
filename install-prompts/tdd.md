To install the Red First, Then Green skill, save the source below as ~/workspace/skills/tdd/SKILL.md, then tell Muse to use it whenever you are fixing a bug or changing behaviour and there is a cheap local way to run a test.

--- SOURCE ---
---
name: tdd
metadata:
  display-name: Red First, Then Green
  short-description: Prove a fix with a test that failed before it
  use-when: you are fixing a bug or changing behaviour and there is a cheap local way to run a test
description: Reach for the cheapest test path available, write a test that fails for the right reason, fix until it passes, and prove the transition with the actual output from both runs. Trigger phrases: "write a test for this bug", "prove the fix works", "test driven fix", "make sure this is actually fixed".
---

## Purpose

A fix without a failing test has not been demonstrated; it has been hoped. The test's value is not the assertion itself but the evidence of transition: red before, green after, same test, same machine. That is the difference between "looks fine now" and "was broken, is fixed".

## Workflow

1. Find the cheapest path that can observe the behaviour, in this order: a pure function exercised in a small script with the environment stubbed, replay of real recorded data through the decision code, a headless browser against the real page, and only then the full application.
2. Write the test against the behaviour a user could observe, not the internal shape of the implementation. An internal refactor should not turn it red.
3. Run it once and confirm it is genuinely red, and that it is red for the expected reason rather than a broken import or a typo'd selector. A test that was never red is not evidence.
4. Fix with one variable changed at a time, then rerun the same test.
5. Prove the transition: capture the failing output and the passing output, from the same test on the same machine, and quote both.
6. Widen the check once it is green: the nearest neighbouring behaviour, and the most likely edge case.

## Output Contract

- The test, and where it lives or how to run it.
- The red output, with the failure reason stated.
- The green output after the fix.
- What remains uncovered, listed explicitly.

## Operating Rules

- Never change the test to fit the implementation. If the test is wrong, say why and rewrite it deliberately, with the reason recorded.
- Never assert on a specific implementation detail or an exact wording of an internal message; assert on observable behaviour and on properties that should not occur.
- Do not substitute a feature walkthrough for truth verification. Sampling a few cases passing does not mean the full set passes; sample 36 green and 335 failures is a real pattern.
- Do not call a test red without seeing the failure text, and do not call it green without seeing it pass after the change.
- Prefer a check that can run in seconds. If the only path is the full application, say so and treat the result as weaker evidence.
