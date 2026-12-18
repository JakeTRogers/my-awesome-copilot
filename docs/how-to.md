# How to use the skills

This walks through the [workflow](../README.md#workflow) one stage at a time, using a single example: letting users export the monthly report as CSV.

> [!NOTE]
> This assumes you have [installed](../README.md#install) the skills a stage needs. `grill-with-docs`, `to-spec`, `to-tickets`, `tdd` and `code-review` come from [Matt Pocock's skills](https://github.com/mattpocock/skills). The examples type a skill as `/name`, the slash command most hosts give it; if yours doesn't, ask for the skill by name ("use the to-spec skill").

## At a glance

| Stage | You type | You get |
| --- | --- | --- |
| [🧰 Set up](#-once-per-repo-set-up-the-tracker) | `/setup-matt-pocock-skills` | The repo's tracker and domain docs set up in `docs/agents/` |
| [💭 Think](#-think-sharpen-the-idea) | `/grill-with-docs <idea>` | A shared understanding, with glossary terms and ADRs along the way |
| [📋 Plan](#-plan-spec-then-tickets) | `/to-spec`, then `/to-tickets #123` | A spec and its tickets on your tracker |
| [🔨 Build](#-build-implement-the-tickets) | `/implement-spec #123` | The tickets built and reviewed on your branch |
| [📝 Commit](#-commit-when-you-change-code-yourself) | "Commit this." | Conventional commits, and fixups for corrections |
| [🚀 Ship](#-ship-write-the-pr) | "Write the PR body." | A PR body with a summary, evidence, risks and issues |
| [💬 Review](#-review-answer-the-comments) | "Address the review comments." | Fixes for the valid comments and a reply on every thread |
| [🔍 Improve](#-improve-find-architecture-worth-deepening) | `/improve-codebase-architecture` | A report of refactors worth making, then a grilling on one |

## 🧰 Once per repo: set up the tracker

**Use it** the first time you run the plan and build stages in a repo.

```text
/setup-matt-pocock-skills
```

It reads the repo (its git remote, `AGENTS.md` or `CLAUDE.md`, any glossary and ADRs), then asks one question at a time: which issue tracker to use, the triage label names if Matt's `triage` is installed, and the domain-doc layout only when the repo has more than one bounded context. It shows you drafts before writing anything.

**You get** `docs/agents/*.md` and an `## Agent skills` section in `AGENTS.md` or `CLAUDE.md` that points to them. Commit them, so later sessions find the tracker without asking.

## 💭 Think: sharpen the idea

**Use it** when you have an idea and want it sharp before you plan. Start a session with the idea in a sentence:

```text
/grill-with-docs Users want to export the monthly report as CSV.
```

The agent interviews you in rounds and gives its recommended answer to every question, so you can often agree in a click. It looks up facts in the code itself and asks you only for decisions. Along the way it challenges fuzzy terms ("by 'report', do you mean the saved Report or the rendered page?"), records settled terms in `GLOSSARY.md`, and offers an ADR only for a decision that is hard to reverse, surprising, and the result of a real trade-off.

**You get** a summary of what you agreed.

> [!TIP]
> Stay in the same session: the conversation is the input to the plan stage.

Two other skills fit this stage:

| Skill | Use it when | You get |
| --- | --- | --- |
| `/not-so-fast` | The question is whether to do it at all | You pick the modes (pre-mortem, red team, compare options and more); after an interview, a verdict (Stop, Rethink, Test first, Proceed with changes, or Proceed) with findings rated Fatal, Serious or Minor, and a decision record when you close |
| `/promptly` | The work is a one-shot task to hand an agent, not a feature to plan | A self-contained prompt under `# PROMPT` |

## 📋 Plan: spec, then tickets

In the same session:

```text
/to-spec
```

It doesn't interview you again. It turns the conversation into a spec, checks with you where the feature will be tested, and publishes it to the tracker with the `ready-for-agent` label.

The spec covers the problem and the solution from the user's point of view, a long list of user stories, implementation and testing decisions, and what is out of scope.

Then break the spec into tickets, naming it:

```text
/to-tickets #123
```

It drafts tickets as thin end-to-end slices, each listing the tickets that block it, and asks whether the size and blocking edges are right. Once you approve, it publishes them in dependency order as sub-issues of the spec, with native blocking links where the tracker has them.

**You get** a spec and its tickets on your tracker, each labelled `ready-for-agent`.

## 🔨 Build: implement the tickets

> [!WARNING]
> Switch to a clean feature branch first: `implement-spec` stops on the default branch or a dirty working tree.

```text
/implement-spec #123
```

Your branch becomes the integration branch. For every ticket that nothing blocks, a subagent builds it test-first with `tdd` in its own git worktree, and lands it on your branch. More tickets start as their blockers land. When all have landed, it runs `code-review` over the whole branch and fixes what the review raises as fixup commits.

```mermaid
flowchart LR
    ready["Unblocked tickets"] --> sub["A subagent per ticket<br/>tdd in its own worktree"]
    sub --> land["Lands on your branch"]
    land -->|unblocks more| ready
    land -->|all landed| check["code-review<br/>over the whole branch"]
    check --> fixups["Fixup commits"]
```

**You get** the branch, the tickets closed, and a report: the commits, which tickets they implement, the review's findings, and any ticket that didn't land, with the branch that holds its work.

## 📝 Commit: when you change code yourself

These start on their own when you ask the agent to commit:

| You say | Skill | What it does |
| --- | --- | --- |
| "Commit this." | `conventional-commit` | Commits what is staged, or everything if nothing is, with a [Conventional Commits](https://www.conventionalcommits.org/) message whose type and scope match recent commits to the same files |
| "The CSV header is wrong in the export commit; fix it." | `fixup-plan` | Works out which commit on the branch each correction belongs to, using `git blame`, and commits one `fixup!` per target, or an `amend!` when a message is wrong |

> [!TIP]
> Fold the fixups into their commits before merging: `git rebase --autosquash main` (Git 2.44 or later).

## 🚀 Ship: write the PR

```text
Write the PR body.
```

`pr` writes four sections:

| Section | What goes in it |
| --- | --- |
| Summary | The smallest diagram that makes the point |
| Evidence | Before and after, or the test that now passes |
| Risks | Only for breaking changes, changed defaults or migrations |
| Issues | A `Closes #n` line for every issue the branch's commits close, tickets already closed included so each links to the PR, and the spec once all its tickets are closed or listed, so merging closes it |

Open the PR with that body using `gh pr create`. When the branch already has an open PR, `pr` updates its body with `gh pr edit`, keeping what is still true.

## 💬 Review: answer the comments

On the PR's branch, with a clean working tree:

```text
Address the review comments.
```

`validate-pr-review-comments` collects the unresolved threads and judges each comment on its merits: valid, partly valid, invalid, already addressed, or obsolete. It shows you that list first. It fixes the valid ones one at a time as fixup commits through `fixup-plan`, then drafts a reply for every thread.

> [!IMPORTANT]
> Nothing is posted until you approve the replies, since reviewers see them at once.

## 🔍 Improve: find architecture worth deepening

```text
/improve-codebase-architecture
```

It explores the code, using `GLOSSARY.md` and your ADRs, and writes an HTML report to your temp directory: one card per candidate, with the files involved, the problem, the proposed change, before and after diagrams, and how strongly it recommends it.

You pick a candidate, and it grills you on it with `grilling` and `domain-modeling`, which leads back to the [plan stage](#-plan-spec-then-tickets).
