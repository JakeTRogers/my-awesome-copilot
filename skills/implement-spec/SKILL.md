---
name: implement-spec
description: "Implement the result of /to-spec and /to-tickets in code, landing every ticket on the current branch."
disable-model-invocation: true
---

You have been provided a spec. This spec should have tickets associated with it, describing how to implement the spec.

The issue tracker should have been provided to you. If not, tell the user to run `/setup-matt-pocock-skills`.

The goal is the entire spec implemented on the current branch, every ticket landed on it and ready for the maintainer's PR to close.

The tickets are not a list of steps. They are a **task graph** with blocking relationships between them. This means there is always a **frontier** of tickets which are ready to be grabbed.

Delegate all hands-on work, including debugging, to subagents, each started with a fresh context window.

Communication to and from subagents should be sparse. Communicate primarily through **context pointers**: to the spec, tickets, research notes, and previous commits. Don't duplicate information already available via pointers.

**Implementer subagents** should be run in the background where possible for maximum concurrency.

## Steps

1. Read the spec and tickets to understand the task graph.

2. (optional) Use an **exploration subagent** to conduct any exploration required by the tickets - relevant codebase files or external documentation. Ensure the exploration subagent can save files - it should save its markdown notes in a directory outside the repo, accessible by all future subagents. This lets **implementer subagents** focus on implementation rather than exploration.

3. **Check the current branch.** Every ticket lands on it by fast-forward, which moves this checkout, so `git branch --show-current` must print a branch other than the default, and `git status --short` must print nothing. If either check fails, stop and ask the user to switch to a feature branch with a clean tree. Record its tip (`git rev-parse HEAD`) as the run's starting point. It is never pushed during the run.

4. Use a fresh **implementer subagent** for each ticket, each in its own worktree on its own branch. Create the worktree yourself from the current branch's tip, `git worktree add <repo root>/.worktrees/ticket-<n> -b ticket-<n> HEAD`, rather than with the Agent tool's worktree isolation, which picks its own branch name: step 5 lands and removes the branch as `ticket-<n>`. Give the subagent the worktree's absolute path and the current branch's name. Each implementer subagent:
   - works only in its worktree;
   - calls the Skill tool with `tdd` to build the ticket;
   - commits through the Skill tool with `conventional-commit`, which commits unsigned in a `.worktrees/` worktree, and gives each commit a ticket footer: `Closes #<n>` on the commit that completes the ticket, `Refs: #<n>` on one that only partly covers it. A `Closes` footer closes the ticket only when the maintainer's PR merges;
   - rebases its branch onto the current branch's tip, unsigned (`git -c commit.gpgsign=false rebase <current branch>`), before reporting done;
   - reports its commit SHAs and anything unresolved.

5. Once an **implementer subagent** completes, fast-forward the current branch to its branch: `git merge --ff-only ticket-<n>`. If the fast-forward is refused because the current branch moved, send the same implementer back to rebase and report again. Once it lands, remove its worktree and branch: `git worktree remove <path>`, then `git branch -d ticket-<n>`.

6. If this changes the **frontier** of available tickets, kick off more **implementer subagents** to work on the new tickets. This allows for maximum concurrency. A blocker counts as satisfied once it has landed on the current branch, since landed tickets stay open until the maintainer's PR closes them.

7. Once all tickets are complete, call the Skill tool with `code-review`, giving the run's starting point from step 3 as the fixed point. Fix all issues raised by the code review in a single fresh **implementer subagent**, in its own worktree and landed as in step 5. Use an unsigned fixup commit for each issue (`git -c commit.gpgsign=false commit --fixup=<sha>`), which the maintainer's `gresign` folds into its target.

8. Report the commits landed since the starting point, the tickets they implement and the code review's reports, so the maintainer's PR can carry them, and tell the maintainer to run `gresign` before pushing. The maintainer's PR must list every landed ticket with `Closes`. Leave the worktree and branch of any ticket that never landed, since they hold the only copy of its work, and name them in the report so the maintainer can recover or delete them.
