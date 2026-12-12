# Contributing

Thanks for improving the set. Keep contributions boring in the good way: clear steps, honest limits, nothing that needs trust on faith.

## Before you open a pull request

1. Edit `skills/<name>/SKILL.md`, never the generated copies.
2. Run:

```bash
python scripts/build_muse.py
python scripts/check.py
```

3. Both must pass. `check.py` verifies frontmatter, the four sections, the trigger phrases, prompt and mirror sync, and a safety scan.

## What a new skill needs

- A folder under `skills/` whose name matches `name` in the frontmatter. Lowercase letters, digits and single hyphens only.
- A one-line `description` between 1 and 1024 characters ending in `Trigger phrases: "…", "…".`
- `metadata.use-when`: a plain sentence completing "use it whenever …", used to build the install prompt.
- The four sections: `## Purpose`, `## Workflow`, `## Output Contract`, `## Operating Rules`.

## Rules we enforce in review

- **No credentials or private context.** No keys, passwords, session data, absolute local paths, host names, account details or client names. Safety text may mention passwords; actual values are rejected.
- **No hidden execution.** A skill must not require opaque installers, downloaded binaries or background services. If a step needs software, say which and why, and provide a route that works without it.
- **No fabricated verification.** Never write that a check ran when it did not. "Not verified" is a valid outcome.
- **Respect access boundaries.** No instructions that bypass paywalls, licence terms, authentication, staging isolation or rate limits.
- **Host neutral.** Do not assume a particular operating system, editor, cloud provider or vendor product. Name a tool only when the workflow genuinely depends on it.
- **Text only.** Muse reads the skill as instructions; it does not run bundled scripts. Keep `SKILL.md` self-contained.
- **Bounded length.** Aim for what fits in a few screens. If a skill needs reference material, put it in a second file and link it explicitly.

## Scope

Good candidates are repeatable jobs with a checkable result: conversions, research workflows, audits, safe operational demos. Poor candidates are personal automation tied to one machine, skills that only make sense with private accounts, and anything that needs a secret to be useful.

## Licence

By contributing you agree your work is released under the repository's MIT licence.
