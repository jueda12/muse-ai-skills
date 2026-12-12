#!/usr/bin/env python3
"""Generate Muse install prompts and Muse Code skill copies from skills/*/SKILL.md.

The canonical source of truth is `skills/<name>/SKILL.md`.
Muse (muse.ai) installs a skill when you paste a prompt that carries the file
contents, so we generate one paste-ready file per skill. Muse Code reads
project skills from `.agents/skills/<name>/SKILL.md`, so we mirror them there.

Run:  python scripts/build_muse.py
"""

from __future__ import annotations

import re
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILLS = ROOT / "skills"
PROMPTS = ROOT / "install-prompts"
MUSE_CODE = ROOT / ".agents" / "skills"

FRONTMATTER = re.compile(r"^---\n(.*?)\n---\n", re.S)


def read_field(frontmatter: str, key: str) -> str:
    for line in frontmatter.splitlines():
        stripped = line.strip()
        if stripped.startswith(f"{key}:"):
            return stripped.split(":", 1)[1].strip()
    return ""


def load(skill_dir: Path) -> tuple[str, str, str, str]:
    """Return (name, display, use_when, body)."""
    text = (skill_dir / "SKILL.md").read_text(encoding="utf-8")
    match = FRONTMATTER.match(text)
    if not match:
        raise SystemExit(f"missing frontmatter: {skill_dir}")
    fm = match.group(1)
    name = read_field(fm, "name")
    display = read_field(fm, "display-name")
    use_when = read_field(fm, "use-when")
    if not name or not use_when:
        raise SystemExit(f"missing name or metadata.use-when: {skill_dir}")
    return name, display, use_when, text


PROMPT_TEMPLATE = (
    "To install the {display} skill, save the source below as "
    "~/workspace/skills/{name}/SKILL.md, then tell Muse to use it whenever {use_when}.\n"
    "\n"
    "--- SOURCE ---\n"
)


def main() -> int:
    PROMPTS.mkdir(exist_ok=True)
    (MUSE_CODE).mkdir(parents=True, exist_ok=True)

    generated = 0
    for skill_dir in sorted(p for p in SKILLS.iterdir() if p.is_dir()):
        name, display, use_when, text = load(skill_dir)
        if name != skill_dir.name:
            raise SystemExit(f"name {name!r} does not match folder {skill_dir.name!r}")

        prompt = PROMPT_TEMPLATE.format(
            display=display or name.replace("-", " ").title(),
            name=name,
            use_when=use_when,
        ) + text
        (PROMPTS / f"{name}.md").write_text(prompt, encoding="utf-8")

        target = MUSE_CODE / name
        target.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(skill_dir / "SKILL.md", target / "SKILL.md")
        generated += 1

    print(f"generated {generated} install prompt(s) and {generated} Muse Code skill cop(ies)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
