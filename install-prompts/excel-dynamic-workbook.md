To install the Excel Dynamic Workbook skill, save the source below as ~/workspace/skills/excel-dynamic-workbook/SKILL.md, then tell Muse to use it whenever you are asked to build an Excel workbook with per-month sheets, lookups or cross-sheet summaries that must stay live.

--- SOURCE ---
---
name: excel-dynamic-workbook
metadata:
  display-name: Excel Dynamic Workbook
  short-description: Build multi-sheet workbooks that recalculate, not pasted values
  use-when: you are asked to build an Excel workbook with per-month sheets, lookups or cross-sheet summaries that must stay live
description: Build and verify multi-sheet Excel workbooks driven by live dynamic-array formulas, choosing formulas that survive month changes and checking every cell against an independently computed expectation. Trigger phrases: "build an excel workbook", "make a monthly summary sheet", "turn this data into a spreadsheet with formulas".
---

## Purpose

A workbook that answers tomorrow's question is built from formulas, not from values computed once and pasted in. The hard part is not writing a formula that works for this month's data; it is writing one that still works when the month, the row count or the sheet name changes, and then proving that it does. This skill builds for the change and verifies against an independent calculation.

## Workflow

1. Fix the data contract first: what a row means, which columns are keys, how a person is identified when names repeat, and what a zero or blank cell means. Ambiguity here produces formulas that are correct but answer the wrong question.
2. Decide the output sheets and, for each, the one question it answers. A summary sheet that mixes two questions cannot be verified.
3. Choose the lookup strategy deliberately. Preserve the source's appearance order when the user expects that order, even if it means more formula work; alphabetical order is a silent behaviour change, not a neutral default.
4. Build with dynamic arrays and named intermediate results, so intermediate steps stay visible: `LET` for aliasing, `FILTER` for narrowing, `XLOOKUP` for lookups, `MAP`/`BYROW` for per-row aggregation, and a single spill for tabular output.
5. Handle the shapes explicitly: a horizontal date header needs a row vector, a vertical list needs a column vector, and mixing the two silently produces a broken spill or a screen of errors.
6. Make month and period selection data-driven. Read the selected period from one cell, derive the sheet name from it, and resolve references from that value rather than hardcoding names, so renaming a sheet does not break the book.
7. Validate inputs at the edge: month labels that may be parsed as dates, numbers that must keep leading zeros, and text that must stay text.
8. Verify by recomputing expectations independently, then compare cell by cell: totals, row counts, ordering, empty periods, and the error paths when the selected sheet does not exist.
9. Report the verification as counts, not adjectives: sheets checked, cells compared, mismatches listed.

## Output Contract

- The workbook, with a short README sheet or note describing the input columns, the selected-period cell, and every sheet's single question.
- A verification summary: per sheet, rows expected versus rows produced, cells compared, mismatches with cell addresses.
- The error behaviour when a period has no data or no matching sheet, stated as the message the user will actually see.
- Anything unverified named explicitly.

## Operating Rules

- Never define a name that looks like a cell address. A short name such as a column letter plus a digit is rejected outright by Excel, and the failure arrives as a generic automation error.
- Do not leave the workbook in manual calculation mode. A file that inherits manual mode can hang or crash when a large dynamic array is assigned, and the crash looks like a formula bug.
- Do not rely on a defined name that enumerates sheets; some workbook formats drop it silently on save.
- Do not overwrite the user's file in place. Copy, build, verify, then replace, so a failed run cannot leave a half-written workbook.
- When driving Excel through automation, prefer a fresh instance over attaching to whatever window is open, and pass fully qualified options; some convenience wrappers silently drop named arguments.
- Do not present a formula as verified because Excel recalculated without an error. Compare against an independently computed value.
- State the locale assumption behind any date or number parsing, and avoid literal month names where a numeric index will do.
