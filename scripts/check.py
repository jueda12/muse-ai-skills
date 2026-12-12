#!/usr/bin/env python3
"""Verify the repository before publishing.

Checks:
  1. Every skills/<name>/SKILL.md has valid Muse / Agent Skills frontmatter.
  2. The description carries trigger phrases, and the four Muse sections exist.
  3. install-prompts/<name>.md is a paste prompt plus a byte-identical copy of the source.
  4. .agents/skills/<name>/SKILL.md is byte-identical to the canonical file.
  5. No credentials, absolute local paths or build artefacts are committed.

Run:  python scripts/build_muse.py && python scripts/check.py
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILLS = ROOT / "skills"
PROMPTS = ROOT / "install-prompts"
MUSE_CODE = ROOT / ".agents" / "skills"
SECTIONS = ("## Purpose", "## Workflow", "## Output Contract", "## Operating Rules")

FRONTMATTER = re.compile(r"^---\n(.*?)\n---\n", re.S)
NAME_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
# Word bans catch leaked private context. Credentials are caught by shape, not by
# mention: safety copy legitimately says "never ask for a password".
BANNED_WORDS = re.compile(r"C:\\\\Users|/d/|CPCE|BrowserOS|Alma", re.I)
BANNED_SHAPES = re.compile(
    r"BEGIN [A-Z ]*PRIVATE KEY"
    r"|sk-[A-Za-z0-9_-]{12,}"
    r"|gh[pousr]_[A-Za-z0-9]{20,}"
    r"|AKIA[0-9A-Z]{16}"
    r"|(?:password|passwd|secret|api[_-]?key|token)\s*[:=]\s*[^\s`'\"]",
    re.I,
)

failures: list[str] = []


def fail(message: str) -> None:
    failures.append(message)


def check_skill(skill_dir: Path) -> None:
    path = skill_dir / "SKILL.md"
    text = path.read_text(encoding="utf-8")
    match = FRONTMATTER.match(text)
    if not match:
        fail(f"{path}: no frontmatter")
        return
    fm = match.group(1)

    def field(key: str) -> str:
        for line in fm.splitlines():
            line = line.strip()
            if line.startswith(f"{key}:"):
                return line.split(":", 1)[1].strip()
        return ""

    name = field("name")
    description = field("description")
    if name != skill_dir.name:
        fail(f"{path}: name {name!r} != folder {skill_dir.name!r}")
    if not NAME_RE.fullmatch(name):
        fail(f"{path}: name must be lowercase letters, digits and single hyphens")
    if not 1 <= len(description) <= 1024:
        fail(f"{path}: description must be 1-1024 characters, got {len(description)}")
    if "Trigger phrases:" not in description:
        fail(f"{path}: description must list Trigger phrases")
    if not field("use-when"):
        fail(f"{path}: metadata.use-when is required for the install prompt")
    for section in SECTIONS:
        if section not in text:
            fail(f"{path}: missing section {section}")

    prompt_path = PROMPTS / f"{name}.md"
    if not prompt_path.exists():
        fail(f"{prompt_path}: missing, run scripts/build_muse.py")
    else:
        prompt = prompt_path.read_text(encoding="utf-8")
        marker = "--- SOURCE ---\n"
        if marker not in prompt:
            fail(f"{prompt_path}: missing --- SOURCE --- marker")
        elif prompt.split(marker, 1)[1] != text:
            fail(f"{prompt_path}: source block drifted from skills/{name}/SKILL.md")
        if "~/workspace/skills/" not in prompt:
            fail(f"{prompt_path}: prompt must state the Muse save path")

    mirror = MUSE_CODE / name / "SKILL.md"
    if not mirror.exists():
        fail(f"{mirror}: missing, run scripts/build_muse.py")
    elif mirror.read_bytes() != path.read_bytes():
        fail(f"{mirror}: out of sync with skills/{name}/SKILL.md")


def main() -> int:
    skill_dirs = sorted(p for p in SKILLS.iterdir() if p.is_dir())
    if not skill_dirs:
        fail("no skills found")

    for skill_dir in skill_dirs:
        check_skill(skill_dir)

    for pattern in ("*.pyc", "*.pyo", "__pycache__"):
        for hit in ROOT.rglob(pattern):
            if ".git" not in hit.parts:
                fail(f"build artefact present: {hit.relative_to(ROOT)}")

    for path in sorted(ROOT.rglob("*.md")):
        if ".git" in path.parts:
            continue
        for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
            for pattern in (BANNED_WORDS, BANNED_SHAPES):
                hit = pattern.search(line)
                if hit:
                    fail(f"{path.relative_to(ROOT)}:{number}: banned string {hit.group(0)!r}")

    if failures:
        print("FAIL")
        for item in failures:
            print(" -", item)
        return 1

    print(f"PASS {len(skill_dirs)} skill(s): frontmatter, sections, prompts, mirrors, safety scan")
    return 0


if __name__ == "__main__":
    sys.exit(main())
