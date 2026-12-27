# my-awesome-copilot

[![Version](https://img.shields.io/github/v/tag/JakeTRogers/my-awesome-copilot?label=version&sort=semver)](https://github.com/JakeTRogers/my-awesome-copilot/tags)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue)](LICENSE)

Selfishly opinionated GitHub Copilot and Claude Code instructions and skills.

> [!NOTE]
> This is not a fork of any canonical "awesome" list. It's a public notebook of the patterns I actually use. If someone else finds it useful, great.

**Jump to:** [Workflow](#workflow) · [Skills](#standalone-skills) · [Install](#install) · [How-to guide](docs/how-to.md) · [Credits](#credits)

## Structure

| Folder | What's in it |
| --- | --- |
| [`skills/`](skills/) | Repeatable problem-solving playbooks, one folder per skill |
| [`instructions/`](instructions/) | Rules of engagement: style, constraints and conventions |

## Skills

### Workflow

The stages I move through, and the skills I type at each one. Thick boxes and arrows are the path most builds take, and dashed boxes sit off it. Unmarked skills live here, ⓜ marks [Matt Pocock's skills](https://github.com/mattpocock/skills), and 🙋 marks [HumanLayer's](https://github.com/humanlayer/skills). The [how-to guide](docs/how-to.md) walks through each stage with an example.

```mermaid
%%{init: {"flowchart": {"wrappingWidth": 400}}}%%
flowchart TD
    setup["<b>Once per repo</b><br/>setup-matt-pocock-skills"]:::side
    upkeep["<b>Maintenance</b><br/>improve-codebase-architecture"]:::side
    think["<b>Think</b><br/>grill-with-docs ⓜ · wayfinder ⓜ<br/>not-so-fast · promptly"]:::spine
    plan["<b>Plan</b><small> (if needed)</small><br/>research ⓜ · prototype ⓜ · to-questionnaire ⓜ"]:::spine
    issue["<b>GitHub Issues</b><br/>ask for an issue, or to-spec ⓜ → to-tickets ⓜ"]:::spine
    incoming["<b>Incoming</b><br/>triage ⓜ · diagnosing-bugs ⓜ"]:::side
    build["<b>Build</b><br/>implement ⓜ · implement-spec"]:::spine
    ship["<b>Ship</b><br/>conventional-commit · fixup-plan · pr"]:::spine
    optimize["<b>Optimize</b><br/>retro ⓜ"]:::side
    respond["<b>Respond</b><br/>validate-pr-review-comments"]:::side

    setup -.-> think
    upkeep -.->|suggestions| think
    think ==> plan
    %% GitHub lays edges out in the order they are written: keep small, medium, large in that order.
    plan -->|small: implement| build
    plan ==> issue
    issue ==>|medium: implement #n| build
    issue -->|large: implement-spec #n| build
    incoming -.-> build
    build ==> ship
    ship -.-> optimize
    ship -.->|reviewers comment| respond

    classDef spine stroke-width:3px
    classDef side stroke-width:1px,stroke-dasharray:5 5
```

**Not drawn.** The agent runs these on its own: `grilling` and `domain-modeling` inside `grill-with-docs`, `tdd` ⓜ and `code-review` ⓜ inside every build, plus `codebase-design` ⓜ and `wizard` ⓜ when a task calls for them. Use `show-me` 🙋, `wait-what` ⓜ and `handoff` ⓜ at any stage.

> [!TIP]
> The map leaves out how Matt routes between his skills: when to clear or compact context, the prototype detour, and which branch fits your situation. His [`ask-matt`](https://github.com/mattpocock/skills/blob/main/skills/engineering/ask-matt/SKILL.md) skill covers that; run `/ask-matt` if you have it installed.

### Standalone Skills

These need nothing else:

| Skill | What it does |
| --- | --- |
| [`conventional-commit`][conventional-commit] | Commits your changes with a Conventional Commits message |
| [`domain-modeling`][domain-modeling] | Keeps a project's `GLOSSARY.md` and ADRs current while you design |
| [`grilling`][grilling] | Interviews you about a plan until you both understand it the same way |
| [`not-so-fast`][not-so-fast] | Plays devil's advocate against a plan or decision and rates what it finds |
| [`pr`][pr] | Writes a PR body: summary, evidence, risks, and the issues it closes |
| [`promptly`][promptly] | Turns a rough idea into a reusable, self-contained prompt |
| [`setup-matt-pocock-skills`][setup-matt-pocock-skills] | Sets up a repo's issue tracker, triage labels and domain docs for the engineering skills |

### Dependencies

Some skills call another skill or need what it produces. Each entry lists everything to install with that skill, nested under the skill that needs it. Skills marked _(mattpocock/skills)_ come from [Matt Pocock's skills](https://github.com/mattpocock/skills); the rest live here.

- [`implement-spec`][implement-spec] — builds a spec's tickets on one branch, a subagent per ticket.
  - [`setup-matt-pocock-skills`][setup-matt-pocock-skills]
  - [`to-spec`][to-spec] _(mattpocock/skills)_
    - [`setup-matt-pocock-skills`][setup-matt-pocock-skills]
  - [`to-tickets`][to-tickets] _(mattpocock/skills)_
    - [`setup-matt-pocock-skills`][setup-matt-pocock-skills]
  - [`tdd`][tdd] _(mattpocock/skills)_
    - [`codebase-design`][codebase-design] _(mattpocock/skills)_
  - [`code-review`][code-review] _(mattpocock/skills)_
    - [`setup-matt-pocock-skills`][setup-matt-pocock-skills]
- [`improve-codebase-architecture`][improve-codebase-architecture] — finds modules worth deepening, reports them as HTML, then grills you on the one you pick.
  - [`codebase-design`][codebase-design] _(mattpocock/skills)_
  - [`domain-modeling`][domain-modeling]
  - [`grilling`][grilling]
- [`validate-pr-review-comments`][validate-pr-review-comments] — triages a PR's review comments, fixes the valid ones and replies to every thread.
  - [`conventional-commit`][conventional-commit]
  - [`fixup-plan`][fixup-plan]
    - [`conventional-commit`][conventional-commit]
- [`fixup-plan`][fixup-plan] — commits corrections to a branch's commits as `fixup!` or `amend!` commits.
  - [`conventional-commit`][conventional-commit]

### Prerequisites

- [ ] A host that runs Agent Skills, such as GitHub Copilot in VS Code, Copilot CLI, claude.ai, Claude desktop or Claude Code.
- [ ] For Copilot, and for skills from other repos, a GitHub CLI with `gh skill`, a preview feature: `gh skill --help` shows whether yours has it.
- [ ] For `pr`, `validate-pr-review-comments` and a GitHub issue tracker, a GitHub CLI signed in with `gh auth login`.
- [ ] For the plan and build stages, an issue tracker that `setup-matt-pocock-skills` can set up: GitHub Issues, GitLab Issues through `glab`, markdown files in the repo, or another tracker you describe to it.
- [ ] For `implement-spec`, a host that can run subagents, since it builds each ticket in its own subagent and git worktree.

### What lands in your repo

Most skills leave only commits, issues and PR text. These write files your teammates will see:

| Skill | Files it writes | When |
| --- | --- | --- |
| `setup-matt-pocock-skills` | `docs/agents/issue-tracker.md` and `docs/agents/domain.md`, plus `docs/agents/triage-labels.md` when Matt's `triage` is installed, and an `## Agent skills` section pointing to them in `AGENTS.md` or `CLAUDE.md` | After you approve its draft |
| `domain-modeling`, also run by `grill-with-docs` and `improve-codebase-architecture` | `GLOSSARY.md` and ADRs under `docs/adr/` | Once the first term or decision is settled |
| `to-spec` and `to-tickets` | The spec and tickets under `.scratch/<feature>/` | Only with a markdown issue tracker |
| `research` | A Markdown file of its findings, where the repo keeps such notes | Each run |
| `to-questionnaire` | `to-questionnaire-<slug>.md` in the current directory | Each run |
| `prototype` | Throwaway code next to what it prototypes, then committed to a branch off main | When it answers its question |

`improve-codebase-architecture` writes its HTML report to your temp directory, not the repo.

### Install

#### Claude: the `jtr` plugin

In claude.ai, Claude desktop and Claude Code, every skill here installs at once as the `jtr` plugin, which updates at each release. Install it one way, not both, or you get a second copy:

**With claude.ai**, which brings it to Claude desktop and Claude Code too: open Plugins > Add > Add marketplace, enter `JakeTRogers/my-awesome-copilot`, add `jtr`, and turn on "Sync automatically".

**With Claude Code alone**, when you don't use claude.ai:

```text
/plugin install jtr --marketplace JakeTRogers/my-awesome-copilot
```

Skills appear as `/jtr:<skill>`, such as `/jtr:grilling`. A bare `/<skill>` works too, as long as no other skill you have installed has that name.

In a claude.ai or Claude desktop chat, use the skills that need no repo or shell: `grilling`, `not-so-fast` and `promptly`. The others run `git` or `gh`, or read and write a repo's files, so they have nothing to act on there. Use them in Claude Code.

The plugin holds only this repo's skills. Matt Pocock's, listed under [Dependencies](#dependencies), and HumanLayer's still install with `gh skill`, as below.

#### Copilot, and skills from other repos: `gh skill`

Install one skill at a time with the GitHub CLI:

```bash
gh skill install --scope user JakeTRogers/my-awesome-copilot <skill>
```

> [!IMPORTANT]
> `--scope user` installs into your home directory, which keeps the skill out of repositories you share. Without it, `gh` asks where to install, with the current repository preselected.

Without `--agent`, `gh` asks which hosts to install for, and you can pick several. To install for one host without the prompt, name it:

```bash
gh skill install --scope user --agent github-copilot JakeTRogers/my-awesome-copilot <skill>
gh skill install --scope user --agent claude-code JakeTRogers/my-awesome-copilot <skill>
```

If you have the plugin, install this repo's skills for Copilot only: a second copy in Claude Code makes a bare `/<skill>` ambiguous.

Install a skill's [dependencies](#dependencies) the same way, with `mattpocock/skills` as the repository for his, and HumanLayer's skills with `humanlayer/skills`:

```bash
gh skill install --scope user mattpocock/skills <skill>
gh skill install --scope user humanlayer/skills <skill>
```

> [!NOTE]
> Each adapted skill replaces Matt's skill of the same name. If you already have his, add `--force`.

Run `gh skill update --all` to update every installed skill.

## Credits

Several skills here are adapted from [Matt Pocock's skills](https://github.com/mattpocock/skills), reworked to fit how I work. [`NOTICE`](NOTICE) carries its license, and [`docs/adapted/`](docs/adapted/) records which upstream version each skill tracks and what I changed.

| Skill here | Adapted from |
| --- | --- |
| [`domain-modeling`][domain-modeling] | [`domain-modeling`](https://github.com/mattpocock/skills/blob/main/skills/engineering/domain-modeling/SKILL.md) |
| [`grilling`][grilling] | [`grilling`](https://github.com/mattpocock/skills/blob/main/skills/productivity/grilling/SKILL.md) |
| [`implement-spec`][implement-spec] | [`implement-spec`](https://github.com/mattpocock/skills/blob/main/skills/engineering/implement-spec/SKILL.md) |
| [`improve-codebase-architecture`][improve-codebase-architecture] | [`improve-codebase-architecture`](https://github.com/mattpocock/skills/blob/main/skills/engineering/improve-codebase-architecture/SKILL.md) |
| [`pr`][pr] | [`pr`](https://github.com/mattpocock/skills/blob/main/skills/engineering/pr/SKILL.md) |
| [`setup-matt-pocock-skills`][setup-matt-pocock-skills] | [`setup-matt-pocock-skills`](https://github.com/mattpocock/skills/blob/main/skills/engineering/setup-matt-pocock-skills/SKILL.md) |

The issue tracker, triage label, and domain docs under `docs/agents/` follow the layout his `setup-matt-pocock-skills` skill creates.

[conventional-commit]: skills/conventional-commit/SKILL.md
[domain-modeling]: skills/domain-modeling/SKILL.md
[fixup-plan]: skills/fixup-plan/SKILL.md
[grilling]: skills/grilling/SKILL.md
[implement-spec]: skills/implement-spec/SKILL.md
[improve-codebase-architecture]: skills/improve-codebase-architecture/SKILL.md
[not-so-fast]: skills/not-so-fast/SKILL.md
[pr]: skills/pr/SKILL.md
[promptly]: skills/promptly/SKILL.md
[setup-matt-pocock-skills]: skills/setup-matt-pocock-skills/SKILL.md
[validate-pr-review-comments]: skills/validate-pr-review-comments/SKILL.md
[code-review]: https://github.com/mattpocock/skills/blob/main/skills/engineering/code-review/SKILL.md
[codebase-design]: https://github.com/mattpocock/skills/blob/main/skills/engineering/codebase-design/SKILL.md
[tdd]: https://github.com/mattpocock/skills/blob/main/skills/engineering/tdd/SKILL.md
[to-spec]: https://github.com/mattpocock/skills/blob/main/skills/engineering/to-spec/SKILL.md
[to-tickets]: https://github.com/mattpocock/skills/blob/main/skills/engineering/to-tickets/SKILL.md
