# Muse AI Skills

A public set of skills for **Muse**, Meta's AI assistant at [muse.ai](https://muse.ai). Each skill is plain text: a `SKILL.md` that tells Muse how to do one job, when to start, what the answer must look like, and what it must never do.

No keys, no installers, no background code. You can read the whole skill before you use it.

## Skills

### Documents and research

| Skill | What it does | Trigger phrases |
|---|---|---|
| `pptx-to-markdown` | Turns a PowerPoint deck into reviewable Markdown notes, keeping slide order, tables and speaker notes, and flagging what did not survive the conversion. | "convert this deck to markdown", "turn the pptx into notes" |
| `academic-literature-search` | Builds a traceable reading list for a research question, checks metadata against public scholarly records, and says what each source does and does not support. | "find papers on", "build a literature list", "do a literature review" |
| `docx-merge-preserving-headers` | Merges two Word files at the package level so each keeps its own headers, footers and page setup, then verifies by rendered line positions. | "merge these word files", "combine two docs but keep headers" |
| `excel-dynamic-workbook` | Builds multi-sheet workbooks on live dynamic-array formulas that survive a month change, and verifies every cell against an independent calculation. | "build an excel workbook", "make a monthly summary sheet" |

### Design and frontend

| Skill | What it does | Trigger phrases |
|---|---|---|
| `taste-skill` | Sets hierarchy, type, palette, responsive composition, interaction states and an anti-generic review before code is written. | "make this UI feel premium", "this page looks AI-generated" |
| `soft-skill` | The craft layer that separates a premium build from a template: spacing scale, type ladder, layered depth, controlled motion, pre-delivery audit. | "make it look expensive", "this feels like a template" |
| `minimalist-skill` | Quiet editorial direction: warm monochrome, strong typographic contrast, flat components, a banned list that keeps it from drifting back. | "make it minimal", "editorial style" |
| `redesign-skill` | Audits an existing interface for generic patterns, ranks fixes by impact against effort, and upgrades without erasing identity. | "redesign this page", "upgrade the design" |
| `stitch-skill` | Writes a `DESIGN.md` with atmosphere dials, palette roles, type ladder, component behaviour and anti-patterns that keeps generated screens consistent. | "write a design system doc", "create DESIGN.md" |
| `web-animation-performance` | Finds the paint-bound property behind jank, replaces it with a compositor-layer equivalent, and measures the difference instead of eyeballing it. | "the animation is janky", "fix animation performance" |

### Engineering discipline

| Skill | What it does | Trigger phrases |
|---|---|---|
| `evidence-based-verification` | Checks the criterion the request actually named, measures the quantity that must change, and separates verified, changed and discussed. | "verify this actually works", "prove it before you say done" |
| `reasoning-discipline` | Evidence and root-cause moves for high-friction work: verify at source, enumerate causes, refresh state, separate fix from mitigation. | "we already tried this", "it failed again" |
| `explain-the-number` | Five questions to answer before reporting any measurement, plus the traps that have already produced convincing false answers. | "where did that number come from", "is it really faster" |
| `blast-radius` | Lists every path a small change can travel, demands a runnable check per path, and requires a proven safety claim. | "will this break anything else", "check the blast radius" |
| `tdd` | Cheapest test path first, a test that fails for the right reason, then proof of the red-to-green transition. | "write a test for this bug", "prove the fix works" |
| `output-skill` | Delivers whole files instead of skeletons: bans elision markers and pauses at a clean boundary when length runs out. | "give me the full file", "don't truncate" |

## Install in Muse

Muse installs a skill from a chat message, not from a marketplace. Every skill has a paste-ready prompt in [`install-prompts/`](install-prompts):

- [`install-prompts/pptx-to-markdown.md`](install-prompts/pptx-to-markdown.md)
- [`install-prompts/academic-literature-search.md`](install-prompts/academic-literature-search.md)
- [`install-prompts/docx-merge-preserving-headers.md`](install-prompts/docx-merge-preserving-headers.md)
- [`install-prompts/excel-dynamic-workbook.md`](install-prompts/excel-dynamic-workbook.md)
- [`install-prompts/taste-skill.md`](install-prompts/taste-skill.md)
- [`install-prompts/soft-skill.md`](install-prompts/soft-skill.md)
- [`install-prompts/minimalist-skill.md`](install-prompts/minimalist-skill.md)
- [`install-prompts/redesign-skill.md`](install-prompts/redesign-skill.md)
- [`install-prompts/stitch-skill.md`](install-prompts/stitch-skill.md)
- [`install-prompts/web-animation-performance.md`](install-prompts/web-animation-performance.md)
- [`install-prompts/evidence-based-verification.md`](install-prompts/evidence-based-verification.md)
- [`install-prompts/reasoning-discipline.md`](install-prompts/reasoning-discipline.md)
- [`install-prompts/explain-the-number.md`](install-prompts/explain-the-number.md)
- [`install-prompts/blast-radius.md`](install-prompts/blast-radius.md)
- [`install-prompts/tdd.md`](install-prompts/tdd.md)
- [`install-prompts/output-skill.md`](install-prompts/output-skill.md)

1. Open the prompt file for the skill you want.
2. Copy the whole file.
3. Paste it into a chat with Muse at [muse.ai](https://muse.ai) and send.
4. Muse saves the source as `~/workspace/skills/<name>/SKILL.md` and replies with the trigger phrases. If the name is already taken, Muse may offer to save it under a different name; keep both or replace.

To update, paste the prompt again. To remove a skill, ask Muse to delete that folder.

## Install in Muse Code

This repo also works as a project skills repo for [Muse Code](https://dev.meta.ai/docs/muse-code/extending#skills), which reads the same `SKILL.md` format from `.agents/skills/`.

```bash
git clone https://github.com/jueda12/muse-ai-skills.git
cd muse-ai-skills
muse skills validate .agents/skills/taste-skill
muse skills install .agents/skills/taste-skill --scope user
```

Or keep the repo as a project and open Muse Code inside it after trusting the workspace.

## Repository layout

```text
skills/<name>/SKILL.md          canonical source, edited by hand
install-prompts/<name>.md       generated paste prompt for Muse
.agents/skills/<name>/SKILL.md  generated mirror for Muse Code
scripts/build_muse.py           regenerate prompts and mirrors
scripts/check.py                verify frontmatter, sync, sections and safety scan
```

Edit the canonical file, then:

```bash
python scripts/build_muse.py
python scripts/check.py
```

Generated files are committed so the install prompts work straight from GitHub. `check.py` fails if a prompt or mirror drifts from its source, so a stale copy cannot be published by accident.

## What a skill looks like

Each file opens with frontmatter holding `name` and a one-line `description` that ends in trigger phrases, followed by four sections:

- **Purpose**: the job and why it is worth doing properly.
- **Workflow**: the steps, in order, including the checks.
- **Output Contract**: the exact shape of the reply.
- **Operating Rules**: hard limits, including what the skill must never do.

## Design rules

- Say what was verified and what was not. A skill that claims an unrun check is worse than one that admits the gap.
- Never ask for, store or repeat credentials.
- Do not assume a specific operating system, tool or vendor. Describe the operation; name a tool only when it is actually present.
- Keep private context out: no absolute local paths, client names, host names or account details.
- Treat access controls, licences, paywalls and staging boundaries as fixed limits, not obstacles.

## Provenance

These skills were written for this repository, drawing on operating experience with agent tooling: measurement traps, layout and animation costs, document package internals, spreadsheet formula behaviour, and verification habits. They are self-contained text; no third-party code is bundled.

## Licence

MIT. See [LICENSE](LICENSE).

This is an independent repository. It is not affiliated with or endorsed by Meta.
