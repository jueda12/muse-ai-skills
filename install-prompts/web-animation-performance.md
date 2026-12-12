To install the Web Animation Performance skill, save the source below as ~/workspace/skills/web-animation-performance/SKILL.md, then tell Muse to use it whenever an animation stutters, a reveal feels heavy, or you need to prove a motion fix actually made it smoother.

--- SOURCE ---
---
name: web-animation-performance
metadata:
  display-name: Web Animation Performance
  short-description: Fix janky animation by fixing what you animate
  use-when: an animation stutters, a reveal feels heavy, or you need to prove a motion fix actually made it smoother
description: Diagnose and fix animation jank in web UI by classifying every animated property as compositor-only or paint-bound, measuring paint cost instead of guessing, and replacing expensive effects with composite-layer equivalents. Trigger phrases: "the animation is janky", "fix animation performance", "why does this stutter", "make the transition smoother".
---

## Purpose

Jank is almost never caused by the animation library. It is caused by animating a property that forces the browser to repaint or re-rasterise every frame, and by effects whose cost is invisible in the code: a drop shadow, a mask, a blur on a full-screen layer. Swapping libraries does not remove that cost, because a timeline is cheap and a repaint is not. This skill finds the expensive property, replaces it with something the compositor can move for free, and measures the difference.

## Workflow

1. Inventory every animated property before touching code: `transform`, `opacity`, `filter`, `box-shadow`, `mask-image`, `background-position`, `width/height/top/left`, `clip-path`, and any custom property driving them. Note which elements and how many instances, since cost multiplies per element.
2. Classify each one. Compositor-friendly: `transform` and `opacity`, on elements the engine can promote. Paint-bound: anything that changes a pixel's source, including animation of `filter`, `mask`, `box-shadow`, `background`, gradients and geometry.
3. Find the multipliers: a `filter` on each of N items re-runs the filter N times per frame; a `filter` on a full-screen ancestor forces that whole surface to be filtered; `backdrop-filter` and `blur` are the most expensive of the family; animating a `mask` re-rasterises the masked subtree.
4. Replace rather than optimise in place. A drop shadow that only needs to sit still becomes a static `box-shadow`. A dissolving shape becomes an opaque layer scaled with `transform`, with the texture baked in and no animated mask. A rotated child inside SVG moves to an HTML wrapper element so the transform is a real compositor transform.
5. Watch for structural traps: `perspective` must sit on the direct parent of the transformed subtree or the 3D effect silently flattens; `transform-style: preserve-3d` is required on the element whose children need it; animation `fill: both` does not keep content hidden after the animation is removed.
6. Check the keyframe contract. The `from` and `to` transform functions must be the same list in the same order, or the engine falls back to matrix interpolation. A singular value such as `scaleY(0)` cannot be interpolated and silently degrades the animation to a hard jump. Use a near-zero value instead.
7. Remove decorative loops that cost more than they look: infinite animations keep layers promoted forever and can steal hit-testing from controls beneath them.
8. Measure, do not eyeball. Two separate questions: how expensive is a frame, and does the motion actually complete. Record paint time with a tracing capture, and freeze an animation with the Web Animations API (`pause()`, set `currentTime`) to inspect the exact frame.
9. Re-measure the same build with the mechanism swapped, so the comparison isolates the change rather than the machine's mood.

## Output Contract

- A table: element, animated property, classification, instance count, verdict.
- The specific replacements made, each in one line, with the reason it is cheaper.
- Before and after numbers from the same environment: paint milliseconds per frame, and style recalculation if relevant.
- What was observed versus what still cannot be observed, stated plainly, including renderer caveats.
- A short list of what was deliberately left alone and why.

## Operating Rules

- Never report an animation as smooth because the code looks right or because tests pass. Tests do not see paint cost.
- Do not measure frame time in a headless or software-rendered browser and present it as real device performance. Say which renderer produced the number.
- Measure the mechanism, not the machine: a comparison between two builds in the same session is evidence, an absolute frame time on a busy laptop is not.
- Do not add a heavier animation library to solve a paint-bound problem. State what the actual cost is before proposing any dependency.
- Do not hide an element with opacity alone when the engine may drop animation fill after removal; use a layout-level removal as the guarantee.
- When screenshotting a frame for review, confirm it came from the current build. Stale captures cause false conclusions in both directions.
