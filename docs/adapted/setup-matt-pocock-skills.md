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

- **The GitHub tracker template closes code tickets through a PR, lets a landed ticket unblock its dependents, and limits "Close" to tickets that ship no code.** A new "Close through a PR" bullet, ahead of **Close**, says a ticket that ships code closes when the PR carrying it merges, through `Closes #<n>` and `Refs: #<n>` commit footers and `Closes #<n>` in the PR body, and counts as done for blocking once its work lands on the current branch. **Blocking** and wayfinding's **Frontier query** treat such a landed blocker as done, not only a closed one. A new **Unblock** bullet after it lifts a landed blocker's edge off a dependent: it comments on the dependent, naming the blocker and the branch it landed on but no commit SHA, then removes the native dependency. **Close** now applies only to tickets that ship no code, such as a research ticket that unblocks others. Wayfinding's **Resolve** closes through whichever of the two fits. Why: the maintainer's PR closes tickets, so skills that resolve tickets "the way the issue tracker closes work", such as implement-spec, leave them open during a run, and their dependents must not wait for the PR. GitHub shows an issue as Blocked while any of its blockers is open, so without **Unblock** a landed ticket's dependents would show as Blocked until the PR merges, even once work on them has started. The comment keeps the record the lifted edge held, and names no SHA because `gresign` rewrites every SHA before the push.
- **The GitHub tracker template drops the paragraph that keeps issues out of `mattpocock/skills` and out of a fork's upstream parent.** Why: the maintainer doesn't run these skills in forks of other people's projects.
- **The GitHub tracker template drops the "Pull requests as a triage surface" section, keeping only its note that issues and PRs share one number space.** `SKILL.md` now says only the GitLab template carries the flag. Why: the maintainer never treats PRs as requests, and a bare `#<n>` in a commit, such as a squash-merge's PR number, still needs resolving.
