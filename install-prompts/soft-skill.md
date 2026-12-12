To install the Agency-Grade Craft skill, save the source below as ~/workspace/skills/soft-skill/SKILL.md, then tell Muse to use it whenever a page already works but looks like a template, and you need the craft details that make it feel commissioned.

--- SOURCE ---
---
name: soft-skill
metadata:
  display-name: Agency-Grade Craft
  short-description: The detail layer that separates premium builds from templates
  use-when: a page already works but looks like a template, and you need the craft details that make it feel commissioned
description: Apply the execution details of a high-end studio build, covering type scale, spacing rhythm, layered depth, card architecture, controlled motion and performance guardrails, then run a pre-delivery audit. Trigger phrases: "make it look expensive", "this feels like a template", "raise the craft level", "polish this landing page".
---

## Purpose

Two pages can share the same layout and one still reads as a template. The difference is craft: whether spacing follows a scale, whether depth is built from layers rather than one shadow, whether type sizes step deliberately, whether motion has weight and timing, whether interactive elements respond like objects. This skill is that detail layer, plus the audit that stops it degrading when code gets generated quickly.

## Workflow

1. Pick a layout archetype on purpose: split composition, offset grid, layered sequence, or quiet single column. Reusing the previous project's shape is how projects start looking alike.
2. Establish the spacing scale and hold it: a small set of steps applied consistently, with section padding generous enough that the page breathes. Arbitrary values between steps are what make a layout feel unstable.
3. Build type as a ladder, not a collection: one display size for the hero, two or three heading steps, one body size, one caption size. Tighten tracking as size grows, relax leading for paragraphs, and cap the measure so lines do not run wide.
4. Construct depth by layering: an outer container with its own hairline and radius, an inner surface inset by a few pixels, and a border or tint difference between them. This reads as physical structure; a single heavy shadow reads as a sticker.
5. Give cards a clear anatomy: optional eyebrow, heading, supporting copy, one primary action, and consistent internal padding. Cards inside cards inside cards is a failure, not a style.
6. Make controls behave: press feedback by slight scale reduction, hover shift that moves content within the button rather than only changing its fill, and a visible focus ring that is not the browser default in an unstyled colour.
7. Add motion with weight: entry transitions of several hundred milliseconds with a custom easing curve, staggered by item, and nothing that animates on scroll handlers. Elements should arrive, not pop.
8. Design the states that get skipped: loading, empty, error, disabled, long content, and narrow viewport. A screen with only its happy state is half a screen.
9. Run the pre-delivery audit below and fix what fails before showing anything.

## Output Contract

- The interface code, with spacing and type expressed as tokens or a small documented scale.
- A craft note listing the archetype chosen, the type ladder, the spacing steps, and the layering approach.
- A completed audit with each item marked pass or not applicable, and a list of anything intentionally left out.
- Known gaps stated plainly, including viewports or states not exercised.

## Operating Rules

- Never animate layout properties. Transform and opacity only, and keep `will-change` to elements currently moving.
- Do not apply blur filters to scrolling containers or large content areas; restrict them to fixed or sticky surfaces such as navigation and overlays.
- Keep decorative grain and noise on a fixed, non-interactive layer so scrolling never re-renders it.
- Use z-index only for systemic layers: sticky navigation, modal, overlay, tooltip. Arbitrary large values are a symptom, not a fix.
- No generic fallback styling delivered as the final answer. If a detail cannot be built, say what is missing rather than shipping a default.
- Do not claim the result looks premium without looking at it; if a screenshot route exists, take it and read the image.
- Keep the audit honest: an unchecked item is unchecked, not passed.
