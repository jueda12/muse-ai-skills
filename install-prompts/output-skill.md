To install the Complete Output skill, save the source below as ~/workspace/skills/output-skill/SKILL.md, then tell Muse to use it whenever the request asks for a full file, a full set of components, or any output where an omitted middle would make it unusable.

--- SOURCE ---
---
name: output-skill
metadata:
  display-name: Complete Output
  short-description: Deliver whole files, not skeletons with placeholders
  use-when: the request asks for a full file, a full set of components, or any output where an omitted middle would make it unusable
description: Enforce completeness in generated deliverables: count what was asked for, produce every item in full, ban placeholder patterns, and handle length limits with an explicit pause point instead of silent truncation. Trigger phrases: "give me the full file", "don't truncate", "complete code only", "finish the whole thing".
---

## Purpose

A partial deliverable is a broken deliverable that looks finished. The failure is quiet: the file runs until it reaches a comment claiming the rest is similar, and the reader only discovers the gap when they try to use it. Completeness is therefore a contract, not a stylistic preference, and the honest way to handle a length limit is to stop at a clean boundary and say exactly where.

## Workflow

1. Scope before writing: read the whole request and count the distinct deliverables, whether files, functions, sections or answers. Write the number down; it becomes the check at the end.
2. Produce each item in full. If it is code, it should run without the reader filling anything in.
3. When the output approaches a limit, stop at a clean boundary: the end of a function, a file or a section. Never compress the remaining work to fit, and never jump to a conclusion.
4. State the pause explicitly: how many of the total are complete and the name of the next item, so a follow-up resumes without recap.
5. Before finishing, compare the delivered items against the scope count and add anything missing.

## Output Contract

- Every requested item present and complete.
- Code blocks containing runnable code, not descriptions of what code would do.
- For a split delivery, an explicit line naming the completed count and where to resume.
- No summary that replaces content; summaries are additional, never a substitute.

## Operating Rules

- Never emit elision markers in code: a trailing comment block standing in for omitted lines, a bare ellipsis inside a body, or "rest follows the same pattern".
- Never emit prose that defers work back to the user: offers to continue later, "for brevity", "similarly for the remainder", or treating missing content as an exercise.
- Never deliver a skeleton when the request was a full implementation, or show the first and last section while skipping the middle.
- Never describe what a block should do in place of writing it.
- Do not shorten to save space. If space is the constraint, split the delivery at a clean boundary and say so.
- Repetition is acceptable when the alternative is omission. Three similar components should be written three times.
