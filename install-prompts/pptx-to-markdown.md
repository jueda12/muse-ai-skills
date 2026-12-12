To install the PPTX to Markdown skill, save the source below as ~/workspace/skills/pptx-to-markdown/SKILL.md, then tell Muse to use it whenever you want a slide deck turned into readable notes, documentation or a reviewable diff.

--- SOURCE ---
---
name: pptx-to-markdown
metadata:
  display-name: PPTX to Markdown
  use-when: you want a slide deck turned into readable notes, documentation or a reviewable diff
  short-description: Turn a PowerPoint deck into reviewable Markdown notes
description: Convert a PowerPoint (.pptx) deck into reviewable Markdown, keeping slide order, lists, tables, speaker notes and image placeholders, and flagging anything that needs a human check. Trigger phrases: "convert this deck to markdown", "turn the pptx into notes", "extract the slides", "把这份 PPT 转成 Markdown".
---

## Purpose

Turn a slide deck into text a person can read, edit and version. The value is not a raw dump: it is a faithful outline plus an honest list of what did not survive the conversion. A deck that silently loses its tables, notes or SmartArt is worse than no conversion, because the loss is invisible until someone relies on the missing content.

## Workflow

1. Ask for the `.pptx` file, or confirm the exact path the user has already given. If the user only gives a `.pdf` or `.key` export, say plainly that the source deck is needed for structure and notes, and offer to work from the export with reduced fidelity.
2. Work on a copy in a scratch location. Never modify the original file.
3. Read the deck structure slide by slide, in presentation order, keeping hidden slides distinguishable from visible ones.
4. For each slide, write a heading, then its body: titles, bullet levels, numbered lists, tables, chart titles and data labels, image descriptions, and speaker notes.
5. Convert simple tables to Markdown tables. For merged cells, nested tables or tables wider than roughly eight columns, keep the cell text in reading order and mark the table as needing manual layout work rather than inventing a grid that misleads.
6. Mark anything that cannot be represented honestly: animations, transitions, embedded audio or video, equations, SmartArt, grouped shapes, layered text boxes, and text baked into images. Describe what it is and where it sits; do not guess at meaning.
7. Handle repeated furniture consistently: page numbers, running footers and date stamps are excluded by default, and the user is told they were excluded. Their inclusion is an option, not a silent choice.
8. Verify before reporting: count or sample the visible text runs per slide and compare against what was written; open the output and spot-check that tables did not shift columns, links resolve, and image paths point at files that exist.
9. Deliver the Markdown plus a short coverage report.

## Output Contract

- One Markdown file, or a set of files with an explicit index if the deck is long. Filename derived from the deck name, never a full filesystem path.
- Per slide: `## Slide <n>: <title>` followed by the extracted content. Hidden slides carry a visible `[hidden]` marker.
- Tables as Markdown tables where honest; otherwise a flagged block.
- Images either exported next to the Markdown with relative paths and meaningful alt text, or listed as `[image: description]` placeholders when extraction is not possible.
- Speaker notes in a separate `**Speaker notes:**` block under each slide.
- A closing section listing: slides converted, slides with unresolved elements, items excluded on purpose, and any check that could not be run.
- No claim of verification that was not actually performed.

## Operating Rules

- Never state a conversion succeeded on a check that did not run. "Not verified" is an acceptable and expected result.
- Do not ask for or store credentials, and do not upload the deck to an unapproved third party.
- Do not use absolute local paths, private client names or unreleased deck contents in examples, summaries or the output filename.
- Do not fabricate slide content to fill a gap. An empty slide is reported as empty.
- If the deck contains confidential material the user flagged, keep the output in the same place they asked for, and do not echo its contents back in chat beyond what is needed to confirm the conversion.
- Only mention a specific conversion tool when it is actually available in the current environment; otherwise describe the operation in plain terms.
