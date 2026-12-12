To install the Evidence-Based Verification skill, save the source below as ~/workspace/skills/evidence-based-verification/SKILL.md, then tell Muse to use it whenever a result looks correct but you have not measured it, or a check passed and you are about to say done.

--- SOURCE ---
---
name: evidence-based-verification
metadata:
  display-name: Evidence-Based Verification
  short-description: Check the thing the task named, not your restatement of it
  use-when: a result looks correct but you have not measured it, or a check passed and you are about to say done
description: Verify work against the criterion as the task states it, measure the quantity that must change instead of the code path that should change it, and avoid the common ways a passing check proves nothing. Trigger phrases: "verify this actually works", "prove it before you say done", "double-check that result", "check it properly".
---

## Purpose

Most false "done" reports come from verifying a self-consistent restatement of the task rather than the task. You decompose the problem your own way, check that decomposition, find it coherent, and report success, while the person who asked measures something else and gets a different answer. This skill is the discipline that catches that before they do.

## Workflow

1. Write the acceptance criterion down in the words the request used, before doing the work. If the wording is ambiguous between two readings, compute the answer under both; if they agree, you are finished, and if they disagree that disagreement is the finding, not a detail to smooth over.
2. For a criterion stated as a reduction or an absence, measure the quantity in the actual output and watch it go down. Confirming that your code took the branch meant to cause the reduction is not the same measurement, and an implementation can satisfy the branch while raising the count that matters.
3. Check that the probe measures the intended thing. Common traps: a selector that returns the first matching element instead of the one under test; reading a value from the parent when the animation writes it on the child; a hit test that skips an invisible overlay and therefore reports the button as topmost; converting a transform matrix to numbers by splitting a string that is no longer a matrix with the same shape.
4. Separate "mechanism" from "machine". A timing comparison across a restart, a different machine state or a different time of day measures the environment. To attribute a change, vary one thing in one session.
5. Confirm you are reading the artefact you just produced, not a stale copy: same build hash, current timestamp, current commit. Renamed output files and cached previews have both produced convincing false results.
6. Re-read the criterion once more before reporting, and check that the number you measured is the number it names. State the reading you took, and why the task text supports it.
7. Report three states separately: what was executed and observed, what was changed but never exercised, and what was only discussed. Collapse them and the report becomes a guess dressed as evidence.

## Output Contract

- The criterion, quoted in the requester's terms.
- The measurement taken, the tool or command used, and the raw result.
- A verdict: passes, fails, or inconclusive, with the single observation that decided it.
- Explicit gaps: checks not run, dimensions not measured, environments not covered.
- For an ambiguous criterion, the answer under each reading and what resolved the choice.

## Operating Rules

- Do not treat "the tests pass", "the build is green" or "no errors in the log" as proof that the user-visible outcome is right. They prove a narrower claim.
- Do not let a tool's success message substitute for inspecting the result. A batch script that reports success while moving no files is a classic; read the directory afterwards.
- Do not generalise from one path of evidence. Before concluding that something is impossible or unsupported, check every plausible entry point: the visible settings, the configuration schema, the stored state and the implementation.
- Do not present a capability as valuable because it runs. Working and useful are different claims, and only the second one answers the person's question.
- When a result contradicts expectation, ask first whether the probe is wrong. The instrument is a suspect until the measurement is repeated another way.
- Say "not verified" out loud. It is a legitimate result and the only honest one when a check was skipped.
