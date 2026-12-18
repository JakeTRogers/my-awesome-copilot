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

The order I reach for them in. Skills marked `*`, drawn with dashed borders, come from [Matt Pocock's skills](https://github.com/mattpocock/skills). The [how-to guide](docs/how-to.md) walks through each stage with an example.

```mermaid
flowchart TD
    setup["setup-matt-pocock-skills<br/>once per repo"]

    subgraph think["Think"]
        direction LR
        grill["grill-with-docs*<br/>runs grilling and domain-modeling"]:::matt
        nsf["not-so-fast<br/>pressure-tests a decision"]
        prompt["promptly<br/>a one-shot prompt instead of a spec"]
    end

    subgraph plan["Plan"]
        direction LR
        spec["to-spec*"]:::matt --> tickets["to-tickets*"]:::matt
    end

    subgraph build["Build"]
        impl["implement-spec<br/>tdd* per ticket, then code-review*"]
    end

    subgraph ship["Commit, ship and review"]
        direction LR
        cc["conventional-commit<br/>fixup-plan for corrections"] --> prbody["pr"] --> answer["validate-pr-review-comments"]
    end

    improve["improve-codebase-architecture"]

    setup --> think --> plan --> build --> ship
    improve --> think

    classDef matt stroke-dasharray: 5 5
```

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

- [ ] A host that runs Agent Skills, such as GitHub Copilot in VS Code, Copilot CLI or Claude Code.
- [ ] A GitHub CLI with `gh skill`, a preview feature: `gh skill --help` shows whether yours has it. `pr`, `validate-pr-review-comments` and a GitHub issue tracker also need `gh auth login`.
- [ ] For the plan and build stages, an issue tracker that `setup-matt-pocock-skills` can set up: GitHub Issues, GitLab Issues through `glab`, markdown files in the repo, or another tracker you describe to it.
- [ ] For `implement-spec`, a host that can run subagents, since it builds each ticket in its own subagent and git worktree.

### What lands in your repo

Most skills leave only commits, issues and PR text. These write files your teammates will see:

| Skill | Files it writes | When |
| --- | --- | --- |
| `setup-matt-pocock-skills` | `docs/agents/issue-tracker.md` and `docs/agents/domain.md`, plus `docs/agents/triage-labels.md` when Matt's `triage` is installed, and an `## Agent skills` section pointing to them in `AGENTS.md` or `CLAUDE.md` | After you approve its draft |
| `domain-modeling`, also run by `grill-with-docs` and `improve-codebase-architecture` | `GLOSSARY.md` and ADRs under `docs/adr/` | Once the first term or decision is settled |
| `to-spec` and `to-tickets` | The spec and tickets under `.scratch/<feature>/` | Only with a markdown issue tracker |

`improve-codebase-architecture` writes its HTML report to your temp directory, not the repo.

### Install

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

Install a skill's [dependencies](#dependencies) the same way, with `mattpocock/skills` as the repository for his:

```bash
gh skill install --scope user mattpocock/skills <skill>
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
