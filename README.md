# my-awesome-copilot

Selfishly opinionated GitHub Copilot and Claude Code instructions and skills.

This is not a fork of any canonical "awesome" list. It's a public notebook of the patterns I actually use.
If someone else finds it useful, great.

## Structure

- `instructions/` — rules of engagement (style, constraints, conventions)
- `skills/` — repeatable problem-solving playbooks + examples (`/pr`, etc.)

## Skills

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
