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
   - calls the Skill tool with `tdd` to build the ticket, testing at the seams the spec's Testing Decisions already agreed with the user;
   - takes the sensible choice wherever the ticket leaves one open, and names it in its report;
   - commits its work, runs the repo's checks, and reports its branch name, its worktree path and anything unresolved.

5. Once an **implementer subagent** completes, land its worktree on the integration branch by fast-forward, leaving no worktree behind. Landing handles an integration branch that moved since the worktree started. If landing stops on the worktree's work, such as on a conflict or on a fold that would change files, send the same implementer back to resolve it and report again.

6. If this changes the **frontier** of available tickets, kick off more **implementer subagents** to work on the new tickets. This allows for maximum concurrency.

7. After the last ticket lands, run the repo's checks once on the integration branch. Give a failure to a fresh **implementer subagent**, and land its fix as in step 5.

8. Call the Skill tool with `code-review` on the integration branch, from the run's starting point. Fix all issues raised by the code review in a single fresh **implementer subagent**, committing each fix as a correction to a commit on the branch or as new work, landed as in step 5.

9. Resolve each landed ticket the way the issue tracker closes work, and report the integration branch: the commits landed since the starting point, the tickets they implement, the code review's reports, and any ticket that never landed, with the worktree and branch that hold its work.

10. Leave an unlanded ticket's worktree and branch in place, since they hold the only copy of its work.
