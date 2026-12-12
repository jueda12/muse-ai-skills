To install the Minimalist Editorial UI skill, save the source below as ~/workspace/skills/minimalist-skill/SKILL.md, then tell Muse to use it whenever the brief calls for a calm, editorial, document-like interface rather than a colourful marketing page.

--- SOURCE ---
---
name: minimalist-skill
metadata:
  display-name: Minimalist Editorial UI
  short-description: Clean, warm, document-style interfaces with nothing wasted
  use-when: the brief calls for a calm, editorial, document-like interface rather than a colourful marketing page
description: Design quiet, editorial interfaces built on a warm monochrome palette, strong typographic contrast, generous whitespace and ultra-flat components, with a short list of banned clichés enforced. Trigger phrases: "make it minimal", "editorial style", "clean documentation-style UI", "quiet luxury interface".
---

## Purpose

Minimalism here is not emptiness. It is a document-like interface where hierarchy comes from type size, weight and whitespace rather than colour, borders and decoration. The look reads expensive because it is restrained and consistent, not because it has effects. This skill gives the palette, the type pairing, the component shapes and the banned defaults that keep a page from drifting back into generic template territory.

## Workflow

1. Decide the canvas first: near-white or warm off-white background, never a saturated colour field. Bring colour in only as meaning.
2. Set type before components. A geometric or neutral sans for body and controls, a serif with tight tracking for display headings and pull quotes, a monospace for code, keystrokes and meta data. Body text in off-black, never pure black, with leading around 1.6. Secondary text in a muted grey one step down.
3. Fix one accent per semantic meaning, using desaturated tints rather than saturated fills: a pale red for errors, pale blue for information, pale green for success, pale amber for pending. Text on those tints is a darker shade of the same hue.
4. Build structure with hairlines, not boxes. One-pixel borders at low contrast, crisp small radii on cards, generous internal padding. No pill-shaped cards, no floating glass panels.
5. Compose sections with macro whitespace: large vertical rhythm between blocks, content measure held to a readable column. If a section feels flat, add depth with a very low opacity image, a soft warm radial light, or a thin geometric line pattern, not with a gradient hero.
6. Keep motion near-invisible: short fade and small upward drift on entry, subtle press feedback on controls, staggered cascade for lists. Entrance animation uses intersection observation, never a scroll listener.
7. Audit against the banned list before delivery and against the contrast and focus requirements.

## Output Contract

- A short design decision note: palette, type pairing, spacing scale, radii, and the accent mapping.
- The interface or component code, with tokens expressed as variables rather than repeated literals.
- A checklist result showing the banned defaults were avoided, contrast met, and focus states present.
- Anything not verified in a real viewport marked as such.

## Operating Rules

- Banned typefaces: the default humanist sans everyone uses, and the standard system stacks used as a fallback excuse. Choose deliberately.
- Banned decoration: heavy drop shadows, coloured hero sections, neon, glassmorphism beyond a subtle sticky bar, gradients as the main visual idea.
- Banned shapes: full pill radius on large containers and primary buttons.
- Banned filler: placeholder names, lorem text, and marketing clichés such as seamless, elevate, unleash, next-gen. Write specific product language.
- No emoji in markup, headings or alt text. Use a consistent icon set drawn at one stroke weight.
- Images must be desaturated and warm, not oversaturated stock. If real assets are missing, use a seeded placeholder service and label it.
- Never animate layout properties; transform and opacity only, and only on elements actually moving.
