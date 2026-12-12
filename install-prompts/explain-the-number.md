To install the Explain the Number skill, save the source below as ~/workspace/skills/explain-the-number/SKILL.md, then tell Muse to use it whenever you are about to report a speedup, latency, frame rate, memory figure, pass rate or cost, or someone asks where a number came from.

--- SOURCE ---
---
name: explain-the-number
metadata:
  display-name: Explain the Number
  short-description: Vet a measurement before reporting or acting on it
  use-when: you are about to report a speedup, latency, frame rate, memory figure, pass rate or cost, or someone asks where a number came from
description: Interrogate any measured number before it reaches a report or a decision: what exactly was measured, what limited it, whether the measurement could be of the wrong thing, whether it repeats, and whether it relates to what the user actually experiences. Trigger phrases: "where did that number come from", "is it really faster", "explain this benchmark", "how do you know it improved".
---

## Purpose

A number carries authority whether or not it earned it. Most wrong numbers in engineering are not fabricated; they are real measurements of the wrong quantity, taken once, under conditions that were not compared fairly. This skill is five questions to answer before the number leaves your mouth, and a set of traps that have already produced convincing false answers.

## Workflow

1. Ask what was measured versus what you actually care about. A proxy is not the thing: cache-hit ratio is not latency, build time is not user-perceived speed, frame count is not smoothness.
2. Name the limiter. If the bottleneck cannot be stated, the measurement is unfinished: a faster parser means nothing if disk I/O dominates.
3. Name at least one alternative explanation that would produce the same reading, then rule it out. "It got faster" and "the machine was less busy" look identical in one run.
4. Check repeatability. One reading is an anecdote. Repeat, ideally alternating, and report the spread rather than the best value.
5. Relate it to the end-to-end experience. A metric that improves while the user-visible result does not is a metric that should not lead the report.
6. Attach a label to every figure: measured, inferred or estimated. Predictions and unobserved causes are estimates and must be marked as such.

## Output Contract

- The number, its label, and the conditions it was taken under.
- What the limiter was, and whether the comparison isolated one variable.
- The spread across repeats, not only the favourable value.
- The relationship to the end-to-end result, stated or explicitly unknown.
- Any measurement that could not be taken, named as a gap.

## Operating Rules

- Never compare two runs taken at different times and call it A/B. Conditions drift: a network path that varies by three times within an hour will manufacture any conclusion you want. Measure both ends inside the same window.
- Do not measure rendering cost with request-animation-frame timing alone in a headless browser that paints nothing; measure the mechanism, for example paint time from a tracing capture, and say which renderer produced it.
- Do not prove that something is covered by hit-testing when the covering element is excluded from hit-testing; read computed style or the rendered image instead.
- Do not parse a transform matrix by splitting a string when the matrix format changed; read the matrix components properly.
- Do not accept a tool's success message as proof of the action. Verify the result, by listing the directory or reading the output.
- Do not confirm that a fix worked by looking at a build or screenshot that may predate it. Check the version identifier first.
- Do not build a universal claim on a single line of evidence. One failing probe proves the probe failed, not the system.
- When quantities change a lot, compare absolute counts, not percentages: percentages can stay flattering while the underlying count doubles.
