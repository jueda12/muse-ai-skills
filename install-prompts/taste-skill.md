To install the Design Taste skill, save the source below as ~/workspace/skills/taste-skill/SKILL.md, then tell Muse to use it whenever you are designing or refining a responsive interface that needs clear hierarchy, restraint, and complete interaction states.

--- SOURCE ---
---
name: taste-skill
metadata:
  display-name: Design Taste
  short-description: Build distinct, polished interfaces without generic defaults
  use-when: you are designing or refining a responsive interface that needs clear hierarchy, restraint, and complete interaction states
description: Guide a polished interface through deliberate typography, calibrated color, responsive composition, useful motion, and a final anti-generic review. Trigger phrases: "make this UI feel premium", "this page looks AI-generated", "improve the visual hierarchy", "polish the frontend design".
---

## Purpose

Create interfaces that feel authored rather than assembled from familiar defaults. Establish a coherent visual system before composing individual sections: a typographic hierarchy that carries meaning, a restrained palette, intentional spatial rhythm, and layout choices that suit the content. Make the design usable at every viewport and account for the loading, empty, error, hover, focus, and pressed states that make a screen credible.

Use three adjustable design dials when the brief does not supply direction: visual variance, motion intensity, and information density. Start from expressive composition, moderate motion, and a comfortably open density; then move the dials only when the product, audience, or task warrants it. A dense operational interface needs different grouping and numerical treatment than an editorial product page.

## Workflow

1. Read the brief and existing interface. Identify the primary action, content hierarchy, audience, device constraints, and any established identity worth preserving. Choose a layout family deliberately rather than reusing the last one: a split composition, an offset grid, a layered sequence, or a quiet editorial flow.
2. Define a compact type system. Pair a distinctive display face with a legible text face; reserve serif display type for editorial or expressive work, not operational software. Use controlled display scale, tight display tracking, relaxed paragraph leading, and a readable text measure of roughly 65 characters. Use tabular or monospaced numerals where scanning data matters.
3. Set the palette before styling details. Keep neutral temperatures consistent, use off-black rather than absolute black, and limit the system to one subdued accent. Let color signal priority, status, and action instead of decorating every surface. Avoid neon glow treatments and large decorative gradient headlines.
4. Build the page from the hierarchy outward. Constrain broad layouts with a readable maximum width, favor grid for multi-column arrangements, and create rhythm with deliberate whitespace. At higher visual variance, prefer asymmetric proportions or varied media sizes over centered symmetry. Do not rely on three identical feature cards as a default pattern.
5. Give containers a job. Use elevation only where it explains hierarchy, containment, or interaction. In dense views, separate information with alignment, dividers, and space instead of boxing every metric. Align shared baselines and action positions; correct small optical imbalances where geometry alone looks wrong.
6. Specify responsive behavior with the composition. Multi-column and overlapping arrangements must simplify to a robust single-column flow on small screens, preserve readable type, avoid horizontal overflow, and keep tap targets comfortably usable. Use safe dynamic viewport sizing for screen-height areas rather than fixed viewport-height assumptions.
7. Design the full interaction cycle. Provide visible keyboard focus, tactile pressed feedback, clear active navigation, composed empty states, shape-matched skeleton loading, and direct inline errors. Reveal changes with restrained transitions; when motion is useful, use transforms and opacity, cascade groups rather than appearing all at once, and honor reduced-motion preferences.
8. Finish with an anti-generic review. Check for default-looking type, arbitrary mixed grays, excessive cards, decorative effects without purpose, fake or clichéd copy, predictable placeholder data, and interaction states that exist only visually. Remove rather than decorate around weak decisions.

## Output Contract

Deliver a concise design direction or implementation-ready specification containing:

- The selected hierarchy, density, variance, and motion intent, plus the reasoning tied to the brief.
- A typography plan with display, body, and numeric roles; scale and spacing guidance; and an accessibility note on readable size and contrast.
- A palette plan naming neutral surfaces, text roles, the one accent, and its functional uses.
- A section or component plan that states the chosen layout, grouping strategy, responsive collapse, and where visual depth is justified.
- Interaction requirements for hover, focus, pressed, loading, empty, and error states, including reduced-motion behavior when motion is present.
- A short final review listing the generic patterns removed, the design risks remaining, and anything that could not be verified in the available environment.

## Operating Rules

- Preserve the product's actual purpose and identity; novelty is not a reason to discard clear navigation, familiar controls, or working behavior.
- Do not select a typeface, icon family, asset, or dependency without confirming it is available or presenting a dependency-free fallback.
- Do not use emoji as interface decoration, anonymous placeholder people, invented precision metrics, lorem ipsum, or generic promotional slogans. Use concrete, contextual content or clearly label unknown content as a draft.
- Do not combine incompatible visual temperatures, scatter accents, overuse rounded cards, or add shadows merely to make a layout seem finished.
- Do not animate layout properties or use expensive visual filters across scrolling content. Keep long-running decoration isolated, optional, and inexpensive; use only transform and opacity for routine motion.
- Do not claim visual, responsive, or accessibility verification without evidence. If the environment supports screenshots, inspect the actual rendered states at representative sizes; otherwise name the checks that remain unverified.
- Keep every design accessible: semantic structure, meaningful text alternatives, visible focus, sufficient contrast, keyboard paths, and motion that can be reduced or stopped.
