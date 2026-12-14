---
upstream: https://github.com/mattpocock/skills
path: skills/engineering/pr
ref: v1.3.2
commit: d1478fcb140db0b93c0c8df17bcfd311844749d0
exclude:
  - 'agents/**'
  - 'CREDITS.md'
---

# pr

## Adaptations

- **The skill carries no credits for `show-me`.** The `metadata.credits` block is gone and `CREDITS.md` is excluded; `NOTICE` carries HumanLayer's license instead. Why: credits here live in the record, the README and `NOTICE`, so installs carry no upstream metadata.
- **"Risks" replaces "Merge Danger", with no door or blast radius.** It appears only when existing users have something to lose, and says who is affected and what they must do. Why: the maintainer dislikes the door metaphor, and a reader can act on who is affected and what to do, not on a rating.
- **An "Issues" section at the bottom lists each issue the PR closes, and a parent issue when the PR closes the last of its open sub-issues.** Why: code tickets close only when the maintainer's PR merges, and GitHub leaves a parent open when its sub-issues close.
- **A section with nothing real to say is left out.** Why: upstream asks for a before and after on every PR, and many changes here, such as docs and skill text, have none, so an agent would pad the section or claim results it never saw.
- **An "Updating an open PR" section edits the PR from its current body.** Upstream writes the body once and says nothing about updates. Why: a body written from scratch loses text added by hand that no commit accounts for.
