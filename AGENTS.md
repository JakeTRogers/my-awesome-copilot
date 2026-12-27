# my-awesome-copilot

Personal collection of GitHub Copilot / Claude Code instructions and skills — a public notebook of patterns actually in use, not an awesome-list fork.

## Commands

- Verify: `pre-commit run --all-files`, which also runs the `scripts/tests/` unittest suite when `scripts/` changes, and checks skills against parts of the Asking and Commit policy conventions below. There is no build, so a change is done when pre-commit passes and the issue's acceptance checks hold.
- Skill discovery: `gh skill install . --from-local` lists every skill users can install.
- Plugin: when `.claude-plugin/` changes, also run `claude plugin validate .`, which checks the plugin files. Keep it out of pre-commit and CI, which have no `claude` CLI.

## Architecture

- `skills/<name>/SKILL.md` — the maintainer's Agent Skills, which work in both Copilot and Claude Code and rely on the Global instructions being loaded with them. Claude's apps install them all at once, as the plugin that `.claude-plugin/` defines. Copilot installs them one at a time with `gh skill install`, so each skill links only to files in its own folder.
- `instructions/` — `applyTo` convention files for other repos to install. No host loads them in this repo.
- `docs/adapted/<name>.md` — the Adaptation record of each Adapted skill. `scripts/sync_upstream.py` and the `/sync-upstream` skill in `.claude/skills/` keep Adapted skills in step with upstream. Both are repo maintenance and never published.
- `justfile` — the maintainer's menu: `lint`, `test`, and one `sync-*` recipe per `scripts/sync_upstream.py` command, so a new command gets its recipe too. Agents run the commands themselves.

## Conventions

- Releases: a PR carries a `cz bump` commit only when its commits call for a release (`feat`, `fix`, `refactor`, `perf` or a breaking change), and leaves the version alone otherwise; CI checks this with `JakeTRogers/version-bump-checker`. The bump regenerates `CHANGELOG.md`, writes the version into `.claude-plugin/plugin.json`, and creates a signed tag. The version, in `.cz.yaml` and `plugin.json` alike, and `CHANGELOG.md` belong to the maintainer.
- Markdown: follow `instructions/markdown.instructions.md` — blank lines around headings/lists/fences, language on every fence, no bare URLs.
- Skills: frontmatter follows the agentskills.io spec, plus host-specific keys such as `disable-model-invocation` where a host needs them; the description states WHAT the skill does and WHEN to use it. An Adapted skill credits its upstream in its Adaptation record, the README's Credits and `NOTICE`, and nowhere in the skill itself, so installs carry no upstream metadata. A commit that changes an Adapted skill's Adaptations also updates the Adaptations list in its record.
- Asking: a skill that asks the user says "through the question tool" and adds only what its own questions need. The "Asking" rules in the maintainer's Global instructions (dotfiles `agents/instructions.md`), which every host loads, cover how each question is shaped, so skills leave those rules to that file.
- Commit policy: who stages and commits a change, in which checkout, whether the commit is signed, and what the maintainer runs afterwards live only in the Global instructions. A commit skill says how to commit and leaves the rest to them. The one exception: a skill that lands other agents' work may restate the outcome in one clause, so it works without them. See `docs/adr/0002-commit-policy-lives-in-the-global-instructions.md`.
- Shared repos: what a skill leaves in a Shared repo, such as `GLOSSARY.md`, `AGENTS.md` or `docs/agents/`, stands on its own for people without the Global instructions or the maintainer's tools.
- Usage docs: a commit that changes which skills a skill calls or needs output from, how it starts, or what it produces also updates the README's Dependencies list and Workflow, and `docs/how-to.md`.

## Gotchas

- Skill bodies embedding markdown templates that contain code fences need 4-backtick outer fences, or the inner fence ends the outer one.
- The repo root is the plugin root. A root-level `agents/`, `commands/`, `hooks/`, `.mcp.json` or any other file or folder Claude loads as a plugin component would join the plugin, and a root-level `bin/` stops claude.ai installing it at all.

## Agent skills

### Issue tracker

GitHub Issues on `JakeTRogers/my-awesome-copilot`, via the `gh` CLI. See `docs/agents/issue-tracker.md`.

### Triage labels

The five default triage labels, each label string the same as its role name, plus the evidence a skill ticket needs before `ready-for-agent`. See `docs/agents/triage-labels.md`.

### Domain docs

Single-context: one `GLOSSARY.md` and `docs/adr/` at the repo root. See `docs/agents/domain.md`.
