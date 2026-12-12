To install the Design System Brief skill, save the source below as ~/workspace/skills/stitch-skill/SKILL.md, then tell Muse to use it whenever you need a single design specification document that keeps generated screens consistent across many prompts.

--- SOURCE ---
---
name: stitch-skill
metadata:
  display-name: Design System Brief
  short-description: Write a DESIGN.md an agent can build screens from
  use-when: you need a single design specification document that keeps generated screens consistent across many prompts
description: Produce a DESIGN.md that encodes atmosphere, palette, typography, component behaviour, layout rules, motion and banned patterns, so that any screen generated from it stays visually consistent. Trigger phrases: "write a design system doc", "create DESIGN.md", "set the visual rules for this product", "keep generated screens consistent".
---

## Purpose

Generated screens drift because each prompt carries its own implicit taste. A design brief fixes the vocabulary: which neutrals, which type ladder, which spacing steps, which patterns are forbidden. The document must be specific enough to be followed and short enough to be read in full at the start of every task. Prose that describes a mood without values is decoration; values without roles are arbitrary.

## Workflow

1. Ask for the product intent and audience; if unavailable, infer from the repo and say what was assumed.
2. Set three dials on a one-to-ten scale and write down the numbers: density, variance and motion. Record the default in the document so later screens do not silently reset them.
3. Define the palette with descriptive name, value and functional role. One accent, moderate saturation, one consistent neutral temperature, off-black instead of pure black. State which colours are forbidden.
4. Fix the type architecture: families with fallbacks, a size ladder with roles, tracking and leading rules, measure limit, and the numeral style for data. State which families are inappropriate for which product type.
5. Specify component behaviour for the pieces that recur: button states and press feedback, card anatomy and when a card is the wrong choice, input layout with label, help and error placement, loading skeleton that matches layout, composed empty state, inline error.
6. Write layout rules: container width, grid over percentage math, vertical rhythm, section spacing steps, and the dynamic viewport unit rule for full-height sections.
7. Write responsive rules as breakpoint behaviour, not as a screenshot description: what reflows, what hides, what changes density.
8. Write the motion section with durations, easing shapes and what is forbidden to animate.
9. List anti-patterns explicitly, including the clichés that generated screens default to.
10. Review the document by generating one small screen from it and checking whether the result follows it without extra prompting. If it does not, the rule was too vague.

## Output Contract

- A single `DESIGN.md` with sections: atmosphere, palette, typography, components, layout, responsive, motion, anti-patterns.
- Every value paired with its role; every rule written as a checkable statement.
- An explicit banned list.
- A short usage note at the top explaining how a task should apply the document.
- Where a decision was assumed rather than given, it is labelled as an assumption.

## Operating Rules

- One accent colour, and no neon or gradient-based brand identity.
- Never pure black for text or canvas; use a near-black with a stated neutral temperature.
- Do not specify generic serif families for editorial use, and do not use serif at all in dashboards or software interfaces.
- Dashboards pair a sans with a monospace and use tabular figures for anything scanned in columns.
- No overlapping text over imagery, no decorative scroll prompts, at most one primary call to action per screen.
- Consistent units and naming inside the document; a rule stated twice with different values is a defect.
- Do not present the document as validated until at least one screen has been generated from it and checked.
