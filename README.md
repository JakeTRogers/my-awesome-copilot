# my-awesome-copilot

Selfishly opinionated GitHub Copilot and Claude Code instructions and skills.

This is not a fork of any canonical "awesome" list. It's a public notebook of the patterns I actually use.
If someone else finds it useful, great.

## Structure

- `instructions/` — rules of engagement (style, constraints, conventions)
- `skills/` — repeatable problem-solving playbooks + examples (`/pr`, etc.)

## Skills

### Workflow

The order I reach for them in. Skills marked `*` come from [Matt Pocock's skills](https://github.com/mattpocock/skills). [`docs/how-to.md`](docs/how-to.md) walks through each stage with an example.

```text
once per repo   setup-matt-pocock-skills
think           grill-with-docs*     runs grilling and domain-modeling
                not-so-fast          pressure-tests a decision; no code
                promptly             a one-shot prompt instead of a spec
plan            to-spec* → to-tickets*
build           implement-spec       tdd* per ticket, then code-review*
commit          conventional-commit  fixup-plan for corrections
ship            pr
review          validate-pr-review-comments
improve         improve-codebase-architecture, then back to think
```

### Standalone Skills

These need nothing else:

- [`conventional-commit`][conventional-commit] — commits your changes with a Conventional Commits message.
- [`domain-modeling`][domain-modeling] — keeps a project's `GLOSSARY.md` and ADRs current while you design.
- [`grilling`][grilling] — interviews you about a plan until you both understand it the same way.
- [`not-so-fast`][not-so-fast] — plays devil's advocate against a plan or decision and rates what it finds.
- [`pr`][pr] — writes a PR body: summary, evidence, risks, and the issues it closes.
- [`promptly`][promptly] — turns a rough idea into a reusable, self-contained prompt.
- [`setup-matt-pocock-skills`][setup-matt-pocock-skills] — sets up a repo's issue tracker, triage labels and domain docs for the engineering skills.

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

### Prerequisites

- A host that runs Agent Skills, such as GitHub Copilot in VS Code, Copilot CLI or Claude Code.
- A GitHub CLI with `gh skill`, a preview feature: `gh skill --help` shows whether yours has it. `pr`, `validate-pr-review-comments` and a GitHub issue tracker also need `gh auth login`.
- For the plan and build stages, an issue tracker that `setup-matt-pocock-skills` can set up: GitHub Issues, GitLab Issues through `glab`, markdown files in the repo, or another tracker you describe to it.
- For `implement-spec`, a host that can run subagents, since it builds each ticket in its own subagent and git worktree.

### What lands in your repo

Most skills leave only commits, issues and PR text. These write files your teammates will see:

- `setup-matt-pocock-skills` writes `docs/agents/issue-tracker.md` and `docs/agents/domain.md`, plus `docs/agents/triage-labels.md` when Matt's `triage` is installed, and adds an `## Agent skills` section pointing to them in `AGENTS.md` or `CLAUDE.md`. It shows you a draft first.
- `domain-modeling`, also run by `grill-with-docs` and `improve-codebase-architecture`, creates `GLOSSARY.md` and ADRs under `docs/adr/` once the first term or decision is settled.
- With a markdown issue tracker, `to-spec` and `to-tickets` write the spec and tickets under `.scratch/<feature>/`.

`improve-codebase-architecture` writes its HTML report to your temp directory, not the repo.

### Install

Install one skill at a time with the GitHub CLI. Without `--agent`, `gh` asks which hosts to install it for, and you can pick several:

```bash
gh skill install --scope user JakeTRogers/my-awesome-copilot <skill>
```

To install for one host without the prompt, name it:

```bash
gh skill install --scope user --agent github-copilot JakeTRogers/my-awesome-copilot <skill>
gh skill install --scope user --agent claude-code JakeTRogers/my-awesome-copilot <skill>
```

`--scope user` installs into your home directory, which keeps the skill out of repositories you share. Without it, `gh` asks where to install, with the current repository preselected.

Install a skill's [dependencies](#dependencies) the same way, swapping in `mattpocock/skills` as the repository for his. Each adapted skill replaces his skill of the same name, so add `--force` if you already have his.

Run `gh skill update --all` to update every installed skill.

## Credits

Several skills here are adapted from [Matt Pocock's skills](https://github.com/mattpocock/skills), reworked to fit how I work. [`NOTICE`](NOTICE) carries its license, and [`docs/adapted/`](docs/adapted/) records which upstream version each skill tracks and what I changed:

- `skills/domain-modeling/` — from `domain-modeling`
- `skills/grilling/` — from `grilling`
- `skills/implement-spec/` — from `implement-spec`
- `skills/improve-codebase-architecture/` — from `improve-codebase-architecture`
- `skills/pr/` — from `pr`
- `skills/setup-matt-pocock-skills/` — from `setup-matt-pocock-skills`

The issue tracker, triage label, and domain docs under `docs/agents/` follow the layout his `setup-matt-pocock-skills` skill creates.
