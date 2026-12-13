---
name: implement-spec
description: "Implement the result of /to-spec and /to-tickets in code."
disable-model-invocation: true
---

You have been provided a spec. This spec should have tickets associated with it, describing how to implement the spec.

The issue tracker should have been provided to you. If not, tell the user to run `/setup-matt-pocock-skills`.

The goal is the entire spec implemented on a single **integration branch**, with every ticket resolved the way the issue tracker closes work.

The tickets are not a list of steps. They are a **task graph** with blocking relationships between them. This means there is always a **frontier** of tickets which are ready to be grabbed.

Delegate all hands-on work, including debugging, to subagents, each started with a fresh context window.

Communication to and from subagents should be sparse. Communicate primarily through **context pointers**: to the spec, tickets, research notes, and previous commits. Don't duplicate information already available via pointers.

**Implementer subagents** should be run in the background where possible for maximum concurrency.

## Steps

1. Read the spec and tickets to understand the task graph.

2. (optional) Use an **exploration subagent** to conduct any exploration required by the tickets - relevant codebase files or external documentation. Ensure the exploration subagent can save files - it should save its markdown notes in a directory outside the repo, accessible by all future subagents. This lets **implementer subagents** focus on implementation rather than exploration.

3. Use the current branch as the integration branch. Every ticket lands on it, which moves this checkout, so it must not be the default branch and the tree must be clean; if either fails, stop and ask the user to switch to a clean feature branch. Record its tip as the run's starting point.

4. Use a fresh **implementer subagent** for each ticket, each in its own worktree on its own branch. Each implementer subagent:
   - confirms its worktree is based on the integration branch before starting, and resets onto it if not;
   - calls the Skill tool with `tdd` to build the ticket;
   - rebases its branch onto the integration branch tip with `git rebase --autosquash`, folding the fixups of its own commits, before reporting done, and reports its branch name and anything unresolved.

5. Once an **implementer subagent** completes, fast-forward the integration branch to its branch. If the integration branch moved in the meantime, send the same implementer back to rebase and report again.
   - Right after the fast-forward, run the issue tracker's **Unblock** operation on each dependent of the landed ticket that is a ticket in this run. Skip this when the issue tracker defines no **Unblock**.
   - A dependent outside the run keeps its edge until the PR merges, since the landed work exists only on the local integration branch.
   - If an unblock fails, carry on, noting the edge for the report.

6. If this changes the **frontier** of available tickets, kick off more **implementer subagents** to work on the new tickets. This allows for maximum concurrency.

7. Once all tickets are complete, call the Skill tool with `code-review` on the integration branch, from the run's starting point. Fix all issues raised by the code review in a single fresh **implementer subagent**, as a fixup commit per issue, landed as in step 5.

8. Resolve each ticket the way the issue tracker closes work, and report the integration branch: the commits landed since the starting point, the tickets they implement, the code review's reports, each blocking edge a failed unblock left in place, and any ticket that never landed, with the worktree and branch that hold its work.

9. Clean up the **implementer subagent** worktrees of landed tickets. Leave an unlanded ticket's worktree and branch in place, since they hold the only copy of its work.
