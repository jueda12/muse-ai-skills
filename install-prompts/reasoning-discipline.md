To install the Reasoning Discipline skill, save the source below as ~/workspace/skills/reasoning-discipline/SKILL.md, then tell Muse to use it whenever a task has failed twice, state may be stale, or pressure is pushing you toward an unverified change.

--- SOURCE ---
---
name: reasoning-discipline
metadata:
  display-name: Reasoning Discipline
  short-description: Evidence and root-cause discipline for high-friction work
  use-when: a task has failed twice, state may be stale, or pressure is pushing you toward an unverified change
description: Slow down high-friction debugging with a fixed set of moves: verify facts at the source, enumerate causes before investigating, refresh state, choose the smallest discriminating test, and separate a real fix from a mitigation. Trigger phrases: "we already tried this", "it failed again", "same error again", "start over and check properly".
---

## Purpose

When work gets hard, the failure mode is not laziness. It is drift: repeating a slightly different version of an attempt that was never going to work, trusting remembered state, or changing the conclusion because someone pushed. This skill is a short pause with specific moves, applied only when the work is genuinely stuck. Routine tasks should not carry the ceremony.

## Workflow

1. Decide whether to trigger. At least one must be true: the same approach failed twice; a decision rests on remembered state; evidence contradicts the current answer; a workaround might be hiding the cause; pressure is pulling toward an unverified change; new information makes the draft structurally wrong.
2. Separate the evidence: observed output, source-backed fact, assumption, guess. Anything unlabelled is treated as a guess.
3. For a non-trivial failure, name at least three plausible causes, including one outside the layer currently being edited. Pulling the third cause out of the list is usually where the real answer is.
4. Choose the cheapest test that distinguishes between those causes. A useful failed test eliminates a hypothesis; a retry with shuffled parameters does not.
5. Refresh state before acting on it: reread the file, re-query the service, recheck the version, rerun the command. Earlier output is not current state once something changed.
6. Classify the change explicitly as resolution, which removes the cause, or mitigation, which reduces impact while the cause remains. A mitigation must stay visible through a log line, an issue or a follow-up check, and must never be reported as a fix.
7. Detach from the draft: ask what you would build if it did not already exist. If the answer has a different shape, replace it rather than layering patches onto sunk effort.
8. Close the loop at the affected boundary, then check the nearest caller, related configuration and the most likely edge case.

## Output Contract

- What was verified, and from which source.
- The cause found, or the hypotheses eliminated and how.
- Whether the change is a resolution or a mitigation, and what remains open if it is the latter.
- The verification performed, at which boundary.
- Remaining risk and the next check.

## Operating Rules

- Do not treat user pressure as evidence. If the evidence did not change, keep the conclusion and restate the evidence once.
- Do not treat confidence as evidence, your own or someone else's.
- Do not repeat a failing call more than twice. Read its exact error, check inputs and environment, then change the route so the next attempt produces new information.
- Do not disguise a mitigation as a fix by suppressing the error or deleting diagnostics.
- Do not stack patches on a draft that is wrong in shape. Replace it and say so.
- An emergency admits a reversible mitigation first, but it must be named as such and revisited for the root cause.
