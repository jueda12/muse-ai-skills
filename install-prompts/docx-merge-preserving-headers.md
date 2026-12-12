To install the Merge Word Documents With Headers skill, save the source below as ~/workspace/skills/docx-merge-preserving-headers/SKILL.md, then tell Muse to use it whenever you need one Word file from two documents and each must keep its own header, footer and page setup.

--- SOURCE ---
---
name: docx-merge-preserving-headers
metadata:
  display-name: Merge Word Documents With Headers
  short-description: Join two Word files without losing either header or footer
  use-when: you need one Word file from two documents and each must keep its own header, footer and page setup
description: Merge two Word documents into one file while each part keeps its own headers, footers, margins and page setup, working at the OOXML package level and verifying by rendered line positions rather than by eye. Trigger phrases: "merge these word files", "combine two docs but keep headers", "join documents with different letterheads".
---

## Purpose

Combining two Word files normally destroys half of what makes them documents. Copy and paste, and Word's own insert-file, carry the body text but drop the source's headers, footers and section settings: the result keeps one letterhead and silently gives the other document's pages the wrong branding, page size or margins. The only reliable route is to treat the merge as a package operation: move body content, keep both sets of section properties, copy the related parts, and fix the relationships.

## Workflow

1. Confirm the goal: one file, both documents' content, each keeping its own header, footer, margins and orientation. If the user only needs the text, a plain text merge is fine and much simpler; say so and skip this skill.
2. Unzip both files and inspect, for each: the body's section properties, the header and footer parts referenced by each section, the relationships those parts depend on, and the content-type declarations.
3. Plan the section layout. The first document's section properties move into the last paragraph of its body. The second document's properties become the body-level section, so the final file has two sections and each keeps its own header and footer set.
4. Move the body: keep the first document's body paragraphs and tables in order, append the second document's body content after the inserted section break, and make sure the file has exactly one body element at the end.
5. Copy the second document's header and footer parts into the package under names that do not collide, add their relationships with fresh relationship ids, and declare every new part in the content types with the correct full part path.
6. Remap everything the copied parts point at: images, fonts, embedded objects. A part referenced by a stale relationship id renders as a broken placeholder rather than an error.
7. Reconcile the two documents' compatibility settings deliberately. Things that change line layout must be decided, not inherited by accident: single-byte and double-byte spacing balance, punctuation compression, and the compatibility mode, which changes how tables are positioned. Removing a setting from one document can shift the pages it came from, so measure before and after.
8. Verify by rendering: convert to PDF and compare each page's line positions and text against the two source renders. Compare per line, not per document, and record where lines differ by more than a point or two.
9. Deliver the merged file plus the verification report, and keep the build script so the merge can be repeated after either source changes.

## Output Contract

- The merged `.docx`.
- A section map: which pages belong to which source, and which header and footer set applies to each.
- A line-position comparison per source page: matched lines, shifted lines with the delta, and any line that changed content.
- A list of settings conflicts found and the value chosen for each, with the reason.
- A repeatable build script if any automation was used.

## Operating Rules

- Never claim the headers survived because the file opens. Open the rendered pages and read the header text on each section.
- Do not edit the source files. Work on copies, and write the output to a new path.
- Do not hand-patch the package with guessed part names: derive names from the section properties and the relationship file, since Word's own naming when converting between formats is not stable.
- A broken content-type path produces a "file appears to be corrupt" dialog, which looks like a body-text problem and wastes hours. Check package paths first when a generated file will not open.
- Do not leave trailing empty pages caused by a leftover paragraph. Deleting the paragraph makes Word add it back; shrink the paragraph's font size and exact line spacing instead.
- Report text loss explicitly. A merge that quietly drops a footer is worse than one that reports a conflict.
