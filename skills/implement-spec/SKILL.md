---
name: implement-spec
description: "Implement the result of /to-spec and /to-tickets in code."
disable-model-invocation: true
metadata:
  upstream: 'https://github.com/mattpocock/skills/tree/v1.3.2/skills/engineering/implement-spec'
---

You have been provided a spec. This spec should have tickets associated with it, describing how to implement the spec.

The issue tracker should have been provided to you. If not, tell the user to run `/setup-matt-pocock-skills`.

The goal is the entire spec implemented on a single local **integration branch**, every ticket landed on it and ready for the maintainer's PR to close.

The tickets are not a list of steps. They are a **task graph** with blocking relationships between them. This means there is always a **frontier** of tickets which are ready to be grabbed.

Start every subagent with a fresh context window.

Communication to and from subagents should be sparse. Communicate primarily through **context pointers**: to the spec, tickets, research notes, and previous commits. Don't duplicate information already available via pointers.

**Implementer subagents** should be run in the background where possible for maximum concurrency.

## Steps

1. Read the spec and tickets to understand the task graph.

2. (optional) Use an **exploration subagent** to conduct any exploration required by the tickets - relevant codebase files or external documentation. Ensure the exploration subagent can save files - it should save its markdown notes in a directory outside the repo, accessible by all future subagents. This lets **implementer subagents** focus on implementation rather than exploration.

3. **Create the integration branch** from the current branch, locally: `git branch <integration> HEAD`. It is never pushed during the run.

4. Use a fresh **implementer subagent** for each ticket, each in its own worktree on its own branch. Each implementer subagent:
   - confirms its worktree is based on the integration branch before starting, and resets onto it if not;
   - calls the Skill tool with `tdd` to build the ticket;
   - gives each commit a ticket footer: `Closes #<n>` on the commit that completes the ticket, `Refs: #<n>` on one that only partly covers it. A `Closes` footer closes the ticket only when the maintainer's PR merges
   - rebases its branch onto the integration branch tip before reporting done;
   - reports its commit SHAs and anything unresolved.

5. Once an **implementer subagent** completes, fast-forward the integration branch to its branch. If the fast-forward is refused because the integration branch moved, send the same implementer back to rebase and report again.

6. If this changes the **frontier** of available tickets, kick off more **implementer subagents** to work on the new tickets. This allows for maximum concurrency. A blocker counts as satisfied once it has landed on the integration branch, since landed tickets stay open until the maintainer's PR closes them.

7. Once all tickets are complete, call the Skill tool with `code-review` on the integration branch. Fix all issues raised by the code review in a single fresh **implementer subagent**, landed as in step 5. Use fixup commits for each issue, so that the final integration branch history can be rebased cleanly.

8. Report the integration branch, its commits, and the tickets it implements. The maintainer's PR must list every one of them with `Closes`.

9. Clean up all **implementer subagent** worktrees.
