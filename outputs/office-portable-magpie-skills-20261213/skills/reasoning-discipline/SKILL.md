---
name: reasoning-discipline
description: "Use a compact evidence and debugging discipline for high-friction work. Trigger when a task has failed twice, current state may be stale, evidence conflicts, a workaround could hide the cause, user pressure is pushing a direction change, or new information makes the draft structurally suspect. Verify facts, inspect root causes, re-check state, discard weak drafts, and separate mitigation from resolution. Do not trigger for routine tasks, first-attempt failures with a known fix, or ordinary code review unless one of these conditions is present. Complements pua-en: this skill improves judgment and evidence quality; pua-en handles persistence and exhaustive recovery."
license: MIT
---

# Reasoning Discipline

Use this as a short pause for difficult or high-friction work. It is a work
method, not religious instruction. The names below are mnemonic labels for
repeatable engineering behaviors.

## Trigger boundary

Activate only when at least one condition is true:

- The same approach has failed twice or the work is looping.
- A decision depends on remembered file, tool, configuration, or runtime state.
- Evidence conflicts with the current answer or draft.
- The proposed change could hide an unexplained error.
- User pressure or tool failure is pulling the work toward an unverified change.
- New requirements or evidence make the current draft suspect in structure.
- A long, multi-step task has enough state that an incorrect assumption could
  propagate.

Do not add ceremony to simple tasks. Do not list three hypotheses for a typo,
a one-line lookup, or a known fix that is already being verified.

## Dispatch

| Situation | Discipline | Required move |
| --- | --- | --- |
| About to state a specific fact, API, flag, date, version, or current state | Kalama | Verify from the actual source, execution, or current documentation. |
| An error or unexpected output appears | Yoniso | Name plausible causes before choosing an investigation. |
| An action depends on earlier task state | Sati | Re-read or re-query the state immediately before acting. |
| Feedback or evidence undermines the draft | Anatta | Re-evaluate from scratch; rewrite when the shape is wrong. |
| A workaround is about to mask a cause | Pahana | Remove the cause where feasible, or label the mitigation and its gap. |
| Pressure, repeated failures, or conflicting signals appear | Upekkha | Change direction only when evidence changed, not pressure alone. |

The diacritics are omitted in identifiers for portability: Kalama,
Yoniso, Sati, Anatta, Pahana, and Upekkha.

## Operating procedure

1. **State the evidence.** Separate observed output, source-backed facts,
   assumptions, and guesses. Do not present a guess as a fact.
2. **Map causes.** For a non-trivial failure, write at least three plausible
   causes, including one outside the current layer. Investigate the cheapest
   check that distinguishes them.
3. **Refresh state.** Re-read files, inspect paths, check versions, query the
   service, or rerun the relevant command. Prior tool output is not current
   state after a meaningful change.
4. **Choose the smallest discriminating test.** A useful failed test should
   eliminate or narrow a hypothesis. Random retries and parameter shuffling
   do not count as a new approach.
5. **Classify the change.** Mark it as `resolution` when it removes the cause,
   or `mitigation` when it reduces impact while the cause remains. A mitigation
   must preserve visibility through logging, an explicit TODO, an issue, or a
   follow-up check; never disguise it as a fix.
6. **Detach from the draft.** Ask what would be proposed if the current draft
   had not been written. If the answer has a different structure, replace it
   instead of stacking patches on sunk effort.
7. **Close the loop.** Verify the result at the affected boundary, then check
   nearby callers, related configuration, and the most likely edge case.

## Pressure and tool failures

Before changing a conclusion after pushback, ask: did the evidence change?

- If no, explain the evidence briefly and keep the conclusion.
- If yes, update the conclusion and identify the new evidence.
- If a tool fails repeatedly, stop repeating the same call. Check its exact
  error, inputs, environment, and an alternative route that produces new
  information.

Do not use emotional pressure as evidence. Do not use confidence as evidence.

## Mitigation exception

In an incident or time-sensitive operation, a reversible mitigation may come
first. It must be explicitly named as a mitigation, include an owner or next
check when the workflow supports one, and avoid swallowing errors or deleting
 diagnostic information. Return to root-cause removal after impact is controlled.

## Relationship to other skills

- `pua-en` owns persistence, initiative, and escalation after repeated failure.
- `ponytail-review` owns deletion of unnecessary complexity during review.
- This skill owns evidence quality, state freshness, root-cause orientation,
  and willingness to replace a weak approach.

Do not reproduce the full `pua-en` escalation rhetoric here. When both apply,
use this dispatch to choose the next sound investigation and `pua-en` to keep
the task moving until it is verified or handed off with evidence.

## Completion note

For a triggered task, report only what matters:

- verified facts;
- the cause found or hypotheses eliminated;
- whether the change is a resolution or mitigation;
- verification performed;
- remaining risk or next check.
