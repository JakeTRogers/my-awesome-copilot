# How to use the skills

This walks through the [workflow](../README.md#workflow) one stage at a time, using a single example: letting users export the monthly report as CSV.

> [!NOTE]
> This assumes you have [installed](../README.md#install) the skills a stage needs. As in the workflow, ⓜ marks [Matt Pocock's skills](https://github.com/mattpocock/skills), 🙋 marks [HumanLayer's](https://github.com/humanlayer/skills), and unmarked skills live here. Matt's [`ask-matt`](https://github.com/mattpocock/skills/blob/main/skills/engineering/ask-matt/SKILL.md) skill routes between his skills in more detail than this guide. The examples type a skill as `/name`, the slash command most hosts give it; if yours doesn't, ask for the skill by name ("use the to-spec skill").

## At a glance

| Stage | You type | You get |
| --- | --- | --- |
| [🧰 Once per repo](#-once-per-repo-set-up-the-tracker) | `/setup-matt-pocock-skills` | The repo's tracker and domain docs set up in `docs/agents/` |
| [💭 Think](#-think-sharpen-the-idea) | `/grill-with-docs <idea>` ⓜ | A shared understanding, with glossary terms and ADRs along the way |
| [📋 Plan](#-plan-fill-the-gaps-if-needed) | `/research` ⓜ, `/prototype` ⓜ or `/to-questionnaire` ⓜ, if needed | Answers to what the thinking left open, then the work sized small, medium or large |
| [🎫 GitHub Issues](#-github-issues-write-down-the-work) | "Write an issue for this." or `/to-spec` ⓜ, then `/to-tickets #123` ⓜ if the work is large | An issue on your tracker, split into tickets when the work is large |
| [🔨 Build](#-build-implement-the-work) | `/implement` ⓜ, `/implement #123` or `/implement-spec #123`, by size | The work built test-first and reviewed on your branch |
| [🚀 Ship](#-ship-commit-and-write-the-pr) | "Commit this.", then "Write the PR body." | Conventional commits, fixups for corrections, and a PR body with a summary, evidence, risks and issues |
| [📈 Optimize](#-optimize-look-back-on-the-build) | `/retro` ⓜ | Changes to the agent's environment that would have helped, most severe first |
| [💬 Respond](#-respond-answer-the-review-comments) | "Address the review comments." | Fixes for the valid comments and a reply on every thread |
| [📥 Incoming](#-incoming-triage-issues-and-diagnose-bugs) | `/triage` ⓜ or `/diagnosing-bugs` ⓜ | Other people's issues made ready to build, and hard bugs fixed with a regression test |
| [🧹 Maintenance](#-maintenance-find-architecture-worth-deepening) | `/improve-codebase-architecture` | A report of refactors worth making, then a grilling on one |
| [🧭 Any stage](#-any-stage-get-unstuck) | `/show-me` 🙋, `/wait-what` ⓜ or `/handoff` ⓜ | A picture, a re-pitch or a handoff document |

## 🧰 Once per repo: set up the tracker

**Use it** before your first issue, tickets or triage in a repo.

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
> Keep the thinking and the issue in one context window: don't clear or compact until the issue, and any tickets, are on your tracker. The conversation is what they're written from.

Other skills fit this stage:

| Skill | Use it when | You get |
| --- | --- | --- |
| `/wayfinder` ⓜ | The effort is too big or too foggy for one session | A map of decision tickets on your tracker, resolved one at a time; when it clears, carry on at [`/to-spec`](#-github-issues-write-down-the-work) |
| `/not-so-fast` | The question is whether to do it at all | You pick the modes (pre-mortem, red team, compare options and more); after an interview, a verdict (Stop, Rethink, Test first, Proceed with changes, or Proceed) with findings rated Fatal, Serious or Minor, and a decision record when you close |
| `/grilling` | You want the interview without the glossary and ADRs, such as for a decision outside a repo or a one-off task to hand to another agent | A shared understanding, then whatever you asked for at the end |

To get a prompt for another agent out of `/grilling`, say so at the start, so that its questions cover what that agent needs to know:

```text
/grilling I want a prompt for a fresh agent that finds out why the monthly report loads slowly. When we're done, write the prompt in a code block and don't do the task. The agent won't see this conversation.
```

Paste the prompt into a new session. If you only think of it mid-interview, ask for the prompt at the end instead.

## 📋 Plan: fill the gaps, if needed

**Use it** when the thinking left a question that talking alone can't settle. Skip it when nothing is open.

| Skill | Use it when | You get |
| --- | --- | --- |
| `/research` ⓜ | A question needs reading, such as docs or API facts | A background agent reads primary sources and leaves a cited Markdown file while you keep working |
| `/prototype` ⓜ | A question needs runnable code to settle, such as a state model or a UI | A throwaway prototype that answers it; Matt moves it to its own session with `/handoff` and back |
| `/to-questionnaire` ⓜ | The answer is in someone else's head | A Markdown questionnaire for that person to fill in |

Whether or not you needed this stage, size the work next. The size picks the path to Build:

| Size | The work | Next |
| --- | --- | --- |
| Small | Fits this session, with nothing worth tracking | [Build](#-build-implement-the-work) right here with `/implement` |
| Medium | Fits one session, but is worth an issue, to track it or to build it in a fresh session | [GitHub Issues](#-github-issues-write-down-the-work) for an issue, then `/implement #123` |
| Large | Too big for one session | [GitHub Issues](#-github-issues-write-down-the-work) for an issue split into tickets, then `/implement-spec #123` |

## 🎫 GitHub Issues: write down the work

**Use it** for medium and large work, still in the session where you did the thinking. Ask for an issue in your own words:

```text
Write an issue for this.
```

The agent writes it from the conversation and files it on the tracker that `setup-matt-pocock-skills` set up.

For a feature that needs user stories, run `/to-spec` instead. It doesn't interview you again. It turns the conversation into a spec, checks with you where the feature will be tested, and publishes it to the tracker with the `ready-for-agent` label. The spec covers the problem and the solution from the user's point of view, a long list of user stories, implementation and testing decisions, and what is out of scope.

For large work, then break the issue into tickets, naming it:

```text
/to-tickets #123
```

It drafts tickets as thin end-to-end slices, each listing the tickets that block it, and asks whether the size and blocking edges are right. Once you approve, it publishes them in dependency order as sub-issues of #123, with native blocking links where the tracker has them.

**You get** an issue on your tracker for medium work. For large work, you get the issue and its tickets, each ticket labelled `ready-for-agent`.

## 🔨 Build: implement the work

Build by the size of the work. Each way drives `tdd` at the agreed seams and runs `code-review` before it finishes:

| Size | You type | What happens |
| --- | --- | --- |
| Small | `/implement` | Builds it right here and commits to the current branch |
| Medium | `/implement #123` | Builds the issue, here or in a fresh session, and commits to the current branch |
| Large | `/implement-spec #123` | Builds every ticket of the issue in parallel on one branch, as below |

To drive a large build yourself instead, build one ticket per fresh session, blockers first: `/implement #124`, then "Close #124." and `/clear` before the next ticket.

A ticket closes as soon as its work is on your branch, without waiting for the PR to merge, since closing it is what unblocks the tickets that wait on it. On GitHub, its closing comment names the branch, so anyone who finds it closed knows the work may not be on the default branch yet. `/implement` doesn't close its ticket, so ask for it as above; `/implement-spec` closes each ticket that landed when it finishes. A medium issue has nothing waiting on it, so it closes when its PR merges.

> [!WARNING]
> Switch to a clean feature branch before `/implement-spec`: it stops on the default branch or a dirty working tree.

```text
/implement-spec #123
```

Your branch becomes the integration branch. For every ticket that nothing blocks, a subagent builds it test-first with `tdd` in its own git worktree, and lands it on your branch. More tickets start as their blockers land. When all have landed, it runs `code-review` over the whole branch and fixes what the review raises: a fixup for each commit it corrects, and a commit of its own for new work.

```mermaid
flowchart LR
    ready["Unblocked tickets"] --> sub["A subagent per ticket<br/>tdd in its own worktree"]
    sub --> land["Lands on your branch"]
    land -->|unblocks more| ready
    land -->|all landed| check["code-review<br/>over the whole branch"]
    check --> fixes["Fixups and<br/>new commits"]
```

**You get**, from `implement-spec`, the branch, each landed ticket closed, and a report: the commits, which tickets they implement, the review's findings, and any ticket that didn't land, left open, with the branch that holds its work.

## 🚀 Ship: commit and write the PR

The build commits its own work. When you change code yourself, ask the agent to commit, and one of these starts on its own:

| You say | Skill | What it does |
| --- | --- | --- |
| "Commit this." | `conventional-commit` | Commits what is staged, or everything if nothing is, with a [Conventional Commits](https://www.conventionalcommits.org/) message whose type and scope match recent commits to the same files |
| "The CSV header is wrong in the export commit; fix it." | `fixup-plan` | Works out which commit on the branch each correction belongs to, using `git blame`, and commits one `fixup!` per target, or an `amend!` when a message is wrong |

> [!TIP]
> Fold the fixups into their commits before merging: `git rebase --autosquash main` (Git 2.44 or later).

Once the work has been through `code-review`, ask for the PR body:

```text
Write the PR body.
```

`pr` writes four sections:

| Section | What goes in it |
| --- | --- |
| Summary | The smallest diagram that makes the point |
| Evidence | Before and after, or the test that now passes |
| Risks | Only for breaking changes, changed defaults or migrations |
| Issues | A `Closes #n` line for every issue the branch's commits close, tickets already closed included so each links to the PR, and a large build's issue once all its tickets are closed or listed, so merging closes it |

Open the PR with that body using `gh pr create`. When the branch already has an open PR, `pr` updates its body with `gh pr edit`, keeping what is still true.

## 📈 Optimize: look back on the build

**Use it** after a build worth learning from, especially one that went sideways, in the same session before you clear it.

```text
/retro
```

`retro` reviews the session and suggests changes to the agent's environment, not the code: navigation pointers, automated checks, coding standards for `code-review` to enforce, steering files and tooling. It lists them most severe first. You can skip it after a smooth build.

## 💬 Respond: answer the review comments

Later, when reviewers comment, on the PR's branch with a clean working tree:

```text
Address the review comments.
```

`validate-pr-review-comments` collects the unresolved threads and judges each comment on its merits: valid, partly valid, invalid, already addressed, or obsolete. It shows you that list first. It fixes the valid ones one at a time as fixup commits through `fixup-plan`, then drafts a reply for every thread.

> [!IMPORTANT]
> Nothing is posted until you approve the replies, since reviewers see them at once.

## 📥 Incoming: triage issues and diagnose bugs

**Use it** when work arrives from outside your own thinking: issues other people filed, or something broken.

| Skill | Use it when | You get |
| --- | --- | --- |
| `/triage` ⓜ | Issues you didn't write pile up, such as bug reports and feature requests | Each issue checked against the code, a bug reproduced, a request grilled into shape if it needs it, then labelled; a `ready-for-agent` issue gets an agent brief |
| `/diagnosing-bugs` ⓜ | Something is broken, failing or slow, and the cause resists a first look | A command that reproduces the bug before any theory, then the fix, with a regression test where a good seam exists |

Triage only issues you didn't create: tickets from `/to-tickets` are agent-ready already. A triaged `ready-for-agent` issue goes to [Build](#-build-implement-the-work) like a medium issue, with `/implement #130`. `diagnosing-bugs` also starts on its own when you say "debug this" or report something broken; once the fix is in, run [`/retro`](#-optimize-look-back-on-the-build) in the same session to ask what would have prevented the bug.

## 🧹 Maintenance: find architecture worth deepening

**Use it** every few days, outside any build, to queue up work rather than do it.

```text
/improve-codebase-architecture
```

It explores the code, using `GLOSSARY.md` and your ADRs, and writes an HTML report to your temp directory: one card per candidate, with the files involved, the problem, the proposed change, before and after diagrams, and how strongly it recommends it.

You pick a candidate, and it grills you on it with `grilling` and `domain-modeling`. What comes out is a suggestion: take it into [Think](#-think-sharpen-the-idea) with `/grill-with-docs`, and on through the stages like any idea.

## 🧭 Any stage: get unstuck

These work at any stage, even in the middle of another skill:

| Skill | Use it when | You get |
| --- | --- | --- |
| `/show-me` 🙋 | A point would be clearer as a picture than as prose | The smallest view that makes it clear, such as pseudocode, a call tree, a Mermaid diagram or a focused HTML page |
| `/wait-what` ⓜ | The agent's last message didn't land | A re-pitch with the context you were missing, in plain English and your glossary's terms |
| `/handoff` ⓜ | The work moves to a new harness, directory or colleague, or you fork a side task mid-stage | A handoff document in your temp directory for a fresh agent to pick up, naming the skills it should call |

The agent also reaches for two skills on its own: `codebase-design` ⓜ when it shapes a module's interface, and `wizard` ⓜ when a step needs a human, such as creating credentials or clicking through a dashboard. `wizard` gives you an interactive bash script that walks you through it.
