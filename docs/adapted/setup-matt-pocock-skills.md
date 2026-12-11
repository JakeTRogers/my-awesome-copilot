---
upstream: https://github.com/mattpocock/skills
path: skills/engineering/setup-matt-pocock-skills
ref: main
commit: de544d8daf3a6da0c6e55fee8b0c136bef0b1b8e
exclude:
  - 'agents/**'
---

# setup-matt-pocock-skills

## Adaptations

- **The GitHub tracker template closes code tickets through a PR, and limits **Close** to tickets that ship no code.** A new "Close through a PR" bullet, ahead of **Close**, says a ticket that ships code closes when the PR carrying it merges, through `Closes #<n>` and `Refs: #<n>` commit footers and `Closes #<n>` in the PR body, and counts as done for blocking once its work lands on the current branch. **Blocking** and wayfinding's **Frontier query** treat such a landed blocker as done, not only a closed one. **Close** now applies only to tickets that ship no code, such as a research ticket that unblocks others. Wayfinding's **Resolve** closes through whichever of the two fits. Why: the maintainer's PR closes tickets, so skills that resolve tickets "the way the issue tracker closes work", such as implement-spec, leave them open during a run, and their dependents must not wait for the PR.
- **The GitHub tracker template drops the paragraph that keeps issues out of `mattpocock/skills` and out of a fork's upstream parent.** Why: the maintainer doesn't run these skills in forks of other people's projects.
- **The GitHub tracker template drops the "Pull requests as a triage surface" section, keeping only its note that issues and PRs share one number space.** `SKILL.md` now says only the GitLab template carries the flag. Why: the maintainer never treats PRs as requests, and a bare `#<n>` in a commit, such as a squash-merge's PR number, still needs resolving.
