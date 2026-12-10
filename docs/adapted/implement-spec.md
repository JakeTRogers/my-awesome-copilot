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

- **Every ticket lands on the current branch by fast-forward.** The run requires a clean feature branch and records its tip as the starting point. Upstream instead uses a separate integration branch, a merger subagent and a draft PR. Why: history stays linear and is signed by the maintainer, and code-review, `gresign` and pull-request all work on the checked-out branch.
- **The orchestrator creates each implementer's worktree itself, at `.worktrees/ticket-<n>` on branch `ticket-<n>`, from the current tip.** Why: `conventional-commit` commits only inside `.worktrees/`, and landing and cleanup need a branch name the orchestrator knows.
- **Implementers commit unsigned through `conventional-commit`, with a `Closes #<n>` or `Refs: #<n>` footer, and rebase unsigned onto the current branch before reporting.** Why: the maintainer signs with `gresign`, and tickets close when the maintainer's PR merges, not during the run.
- **Code review runs from the run's starting point, and its fixes land as unsigned fixup commits.** Why: `gresign` folds them into their targets, so the branch reads as one commit per change.
- **The run ends with a report and a `gresign` reminder, never a push or a PR, and leaves any unlanded ticket's worktree and branch in place.** The report carries the code review's reports, which upstream comments on its draft PR. Why: pushing and PRs belong to the maintainer, and an unlanded worktree holds the only copy of that work.
