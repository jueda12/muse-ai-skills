To install the Academic Literature Search skill, save the source below as ~/workspace/skills/academic-literature-search/SKILL.md, then tell Muse to use it whenever you need papers on a topic, a literature list or a check on whether a source really supports a claim.

--- SOURCE ---
---
name: academic-literature-search
metadata:
  display-name: Academic Literature Search
  use-when: you need papers on a topic, a literature list or a check on whether a source really supports a claim
  short-description: Find, screen and verify academic literature lawfully
description: Build a traceable, relevance-screened reading list for a research question, verify metadata against public scholarly sources, and state honestly what each source does and does not support. Trigger phrases: "find papers on", "build a literature list", "do a literature review", "帮我找论文".
---

## Purpose

Produce a defensible reading list, not a pile of search hits. The job is to separate four things people routinely blur: a paper that is on topic, a paper that measures the construct the user cares about, a paper that supports the claim being made, and a paper the user has actually read. Every entry states which of these it is.

## Workflow

1. Turn the request into a short search brief: the claim or question being examined, core concepts with synonyms and exclusions, and any constraints on years, discipline, region, method, language or publication type. Ask only about gaps that would materially change the result; otherwise take a reasonable default and label it as an assumption.
2. Search several complementary public sources rather than one, and normalise each candidate to title, authors, year, venue and DOI. Deduplicate by DOI first, then by normalised title.
3. Balance the set: foundational work, recent work, a review or two if they exist, and direct empirical or normative sources. Citation counts are a lead, never a quality verdict.
4. Screen each candidate on: topic match, construct match, population or jurisdiction match, evidence role (direct empirical, theoretical, review, normative, background), and availability (abstract only, open full text, licensed full text).
5. Treat abstract-level judgement as provisional and say so. Record a reason for every include, hold and exclude.
6. For any source that will carry a conclusion, work from the full text where the user has lawful access: read method, sample, results, limitations and conclusion. Separate what the authors found from what they cite and from what they speculate.
7. Grade each read source as directly supports, partially supports, background only, does not support, or contradicts, and cite the section or page that justifies the grade.
8. Report the list with its verification level attached to every row.

## Output Contract

- A table of roughly six to fifteen priority sources with columns: priority, source (authors, year, title, venue, stable DOI or publisher link), why it matches, evidence role, verification level, access status.
- For each claim in the user's question: the sources that can carry it, the sources that cannot, and any conclusion the current set does not support.
- Explicit separation of three states: full text read and checked, abstract screened only, and not yet obtained.
- A suggested reading order, and the gaps worth filling next.
- In a read-only request, everything appears in the reply; no files are created unless the user asked for a file.

## Operating Rules

- Never request, record or repeat passwords, one-time codes, session data, cookies or proxy links.
- Never bypass paywalls, licence terms, access controls or bot protections. If access has expired, stop and ask the user to sign in themselves.
- Do not cite a source whose metadata you have not checked against a public record.
- Do not present a title or abstract as proof of a finding. Claims about results require the results section.
- Do not invent DOIs, page numbers, quotes or statistics. If a detail is unavailable, mark it unavailable.
- Flag preprints and non-peer-reviewed material as such, and note when a source is retracted or heavily contested.
- Keep the user's confidential research question out of third-party services unless they have agreed to that.
