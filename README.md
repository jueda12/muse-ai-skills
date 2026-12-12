# Muse AI Skills

A small, public set of skills for **Muse**, Meta's AI assistant at [muse.ai](https://muse.ai). Each skill is plain text: a `SKILL.md` that tells Muse how to do one job, when to start, what the answer must look like, and what it must never do.

No API keys, no installers, no background code. You read the whole skill before you use it.

## Skills

| Skill | What it does | Trigger phrases |
|---|---|---|
| `pptx-to-markdown` | Turns a PowerPoint deck into reviewable Markdown notes, keeping slide order, tables and speaker notes, and flagging what did not survive the conversion. | "convert this deck to markdown", "turn the pptx into notes", "extract the slides" |
| `academic-literature-search` | Builds a traceable reading list for a research question, checks metadata against public scholarly records, and says what each source does and does not support. | "find papers on", "build a literature list", "do a literature review" |
| `php-shared-session-failover-demo` | Plans and evidences a staging demo that PHP server-side sessions survive a load-balancer failover, with a redacted probe page and a real rollback. | "demo shared php sessions", "prove session failover", "test session persistence across nodes" |
| `web-animation-performance` | Finds the paint-bound property behind a janky animation, replaces it with a compositor-layer equivalent, and measures the difference instead of eyeballing it. | "the animation is janky", "fix animation performance", "why does this stutter" |
| `docx-merge-preserving-headers` | Merges two Word files at the package level so each keeps its own headers, footers and page setup, then verifies by rendered line positions. | "merge these word files", "combine two docs but keep headers" |
| `excel-dynamic-workbook` | Builds multi-sheet workbooks on live dynamic-array formulas that survive a month change, and verifies every cell against an independent calculation. | "build an excel workbook", "make a monthly summary sheet" |
| `evidence-based-verification` | Checks the criterion the request actually named, measures the quantity that must change, and reports verified, changed and discussed as separate states. | "verify this actually works", "prove it before you say done" |

## Install in Muse

Muse installs a skill from a chat message, not from a marketplace. Every skill has a paste-ready prompt in [`install-prompts/`](install-prompts):

- [`install-prompts/pptx-to-markdown.md`](install-prompts/pptx-to-markdown.md)
- [`install-prompts/academic-literature-search.md`](install-prompts/academic-literature-search.md)
- [`install-prompts/php-shared-session-failover-demo.md`](install-prompts/php-shared-session-failover-demo.md)
- [`install-prompts/web-animation-performance.md`](install-prompts/web-animation-performance.md)
- [`install-prompts/docx-merge-preserving-headers.md`](install-prompts/docx-merge-preserving-headers.md)
- [`install-prompts/excel-dynamic-workbook.md`](install-prompts/excel-dynamic-workbook.md)
- [`install-prompts/evidence-based-verification.md`](install-prompts/evidence-based-verification.md)

1. Open the prompt file for the skill you want, for example [`install-prompts/pptx-to-markdown.md`](install-prompts/pptx-to-markdown.md).
2. Copy the whole file.
3. Paste it into a chat with Muse at [muse.ai](https://muse.ai) and send.
4. Muse saves the source as `~/workspace/skills/<name>/SKILL.md` and replies with the trigger phrases. If the name is already taken, Muse may offer to save it under a different name; keep both or replace.

To update, paste the prompt again. To remove a skill, ask Muse to delete that folder.

## Install in Muse Code

This repo also works as a project skills repo for [Muse Code](https://dev.meta.ai/docs/muse-code/extending#skills), which reads the same `SKILL.md` format from `.agents/skills/`.

```bash
git clone https://github.com/jueda12/muse-ai-skills.git
cd muse-ai-skills
muse skills validate .agents/skills/pptx-to-markdown
muse skills install .agents/skills/pptx-to-markdown --scope user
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

## Licence

MIT. See [LICENSE](LICENSE).

This is an independent repository. It is not affiliated with or endorsed by Meta.
