---
upstream: https://github.com/mattpocock/skills
path: skills/engineering/implement-spec
ref: main
commit: de544d8daf3a6da0c6e55fee8b0c136bef0b1b8e
exclude:
  - 'agents/**'
---

# implement-spec

## Adaptations

- **The integration branch is the current branch, and every ticket lands on it by fast-forward.** The run requires a clean feature branch and records its tip as the starting point. Upstream instead creates a new integration branch, lands tickets with a merger subagent and opens a draft PR. Why: history stays linear and is signed by the maintainer, and code-review, `gresign` and pull-request all work on the checked-out branch.
- **Implementers rebase onto the integration branch instead of merging it in, and report their branch name.** Why: the fast-forward needs a rebased branch.
- **Code review runs from the run's starting point, and its fixes land as fixup commits.** Why: the review covers only this run's commits, and `gresign` folds the fixups into their targets, so the branch reads as one commit per change.
- **The run ends with a report, never a PR, and cleanup leaves any unlanded ticket's worktree and branch in place.** The report carries the code review's reports, which upstream comments on its draft PR. Tickets still resolve the way the issue tracker closes work, which for code is the maintainer's PR. Why: pushing and PRs belong to the maintainer, and an unlanded worktree holds the only copy of that work.
