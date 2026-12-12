To install the Blast Radius skill, save the source below as ~/workspace/skills/blast-radius/SKILL.md, then tell Muse to use it whenever a change touches shared state, timing, configuration or anything with more than one entry point, and someone asks what else it affects.

--- SOURCE ---
---
name: blast-radius
metadata:
  display-name: Blast Radius
  short-description: List what else a small change can break, and prove it safe
  use-when: a change touches shared state, timing, configuration or anything with more than one entry point, and someone asks what else it affects
description: Enumerate every path a change can travel, demand one executable check per path, and require at least one safety claim to be proven by running something rather than by reading the code. Trigger phrases: "will this break anything else", "what else does this touch", "check the blast radius", "is this change safe".
---

## Purpose

"This change is small" is a statement about the diff, not about the impact. Small diffs break other features through shared state, duplicated entry points, configuration that is written but never read, and timing assumptions. The answer to "will this break anything" cannot be "probably not"; it has to be a list of paths and at least one executed check.

## Workflow

1. Enumerate the entry points into the changed code: which callers reach it, which configuration or data feeds it, which consumers read its output (screen, file, database, another process), and whether a second entry point performs the same job. Two entry points mean two behaviours that will drift.
2. For each path, define a check that can actually run: a command, an assertion, a query. Reading the code and concluding it looks fine is not a check.
3. Ask the recurring questions below for the kind of system you are touching, since these are the classes of failure that repeat.
4. Execute at least one check that would fail if the change were unsafe, and record its output.
5. Report: which paths are affected, which checks ran, what they returned, and what remains uncovered.

## Output Contract

- A list of affected paths, each with the check used and its result.
- At least one safety claim backed by an executed check, quoted with its output.
- The paths that could not be checked, and the reason.
- A one-line verdict: safe within the checked scope, or unsafe with the failing path named.

## Operating Rules

- Treat shared state and asynchronous ordering as the highest-risk class. Every cleanup or async operation needs a named owner that only mutates state it owns, and an API that does work then registers a callback must assume the callback can fire synchronously. Register first.
- Assume that configuration written in one place may never be read by the code that should honour it. Verify the read, not the write.
- Check whether one flag is carrying two meanings. A single boolean used for "busy" and "overlay visible" will eventually be true for the wrong reason.
- Check for layered overrides that silently replace semantics rather than styling: a later block setting a resting value can make an earlier effect permanent.
- Check dimensions and shapes: a row vector where a column vector is expected, or a per-row aggregation where a per-column one was needed, produces wrong output that still looks plausible.
- Check for duplicate startup or trigger paths, where both run because neither is atomic with the other.
- Treat a green build as a narrow claim. Bundlers do not resolve undefined identifiers at runtime; a build can pass while the page throws on first use.
- Do not let bookkeeping, telemetry or logging failures break the user-visible result.
