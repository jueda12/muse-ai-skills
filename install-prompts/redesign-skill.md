To install the Premium Redesign Audit skill, save the source below as ~/workspace/skills/redesign-skill/SKILL.md, then tell Muse to use it whenever an existing page or app works but looks templated, and you need a prioritised upgrade plan rather than a rewrite.

--- SOURCE ---
---
name: redesign-skill
metadata:
  display-name: Premium Redesign Audit
  short-description: Turn an existing site from generic to deliberate
  use-when: an existing page or app works but looks templated, and you need a prioritised upgrade plan rather than a rewrite
description: Audit an existing interface for generic patterns, rank the fixes by visual impact against effort, and carry out a redesign that keeps the brand while adding hierarchy, depth, believable content and complete states. Trigger phrases: "redesign this page", "make this site look better", "upgrade the design", "this looks like a template".
---

## Purpose

A redesign fails when it starts from taste and ends in a rewrite. The productive version starts from evidence: what exactly makes the current screen look generic, which of those causes costs the most perceived quality, and which can be fixed without touching the parts that already work. Two identical-looking sites differ by a short list of specific habits, and most of that list is cheap to fix.

## Workflow

1. Capture the current state: screenshots at desktop and mobile widths, plus the states that exist (loading, empty, error). Without a baseline you cannot show the redesign improved anything.
2. Audit against the generic-pattern list below and record each hit with its location. Do not summarise as "looks plain"; name the pattern.
3. Grade each finding on two axes: visual impact and effort. Anything high impact and low effort goes first, because a handful of those usually produces most of the perceived change.
4. Preserve what carries identity: logo, brand type, core colour, tone of voice, and any component users already rely on. A redesign that erases recognition has traded one generic look for another.
5. Rebuild the composition before restyling details. Fix the all-centred layout, the three equal feature cards, the missing max-width, the uniform radius, the flat stacking with no overlap or depth.
6. Replace content, not just styling. Real names, organic numbers, specific product language, plausible dates. Placeholder copy is one of the loudest generic signals and survives most visual work.
7. Complete the state set: hover, active, focus ring, loading skeleton that matches layout, composed empty state, inline error. Missing states are what make a polished mock read as unfinished.
8. Verify by comparing before and after at the same viewport, checking that nothing regressed, and confirming the page still meets contrast and keyboard requirements.

## Output Contract

- An audit table: pattern found, where, impact, effort, recommended action.
- A prioritised plan grouped into first pass and later passes, with the reason for the order.
- The redesigned result, and a before-and-after comparison at matched widths.
- A list of what was deliberately preserved and what was intentionally left alone.
- Any claim about improvement tied to an observed difference, not to a preference.

## Operating Rules

- Do not redesign by replacing everything. Keep identity, change habits.
- Do not present an opinion as a finding: "the hero is weak" is not an audit item, "the hero is centred with no max-width and three equal cards below" is.
- No full-height sections sized by viewport height alone; use a dynamic viewport unit so mobile browsers do not jump.
- No equal-height card rows forced by flexbox when content lengths differ; pin actions to the bottom instead so they line up.
- No arbitrary z-index, no dead links, no alert dialogs for errors, no spinners where a skeleton fits the layout.
- Do not claim the redesign looks better without looking at the rendered result at both widths.
- If the environment cannot render or screenshot, say the visual check is unverified and restrict claims accordingly.
