# my-awesome-copilot

Personal collection of GitHub Copilot / Claude Code instructions and skills — a public notebook of patterns actually in use, not an awesome-list fork.

## Commands

- Verify: `pre-commit run --all-files`. There is no build or test suite, so a change is done when pre-commit passes and the issue's acceptance checks hold.
- Skill discovery: `gh skill install . --from-local` lists every skill users can install.

## Architecture

- `skills/<name>/SKILL.md` — portable Agent Skills for Copilot and Claude Code. Users install them one at a time with `gh skill install`, so each skill is self-contained: it links only to files in its own folder.
- `instructions/` — `applyTo` convention files for other repos to install. No host loads them in this repo.

## Conventions

- Releases: every PR carries a `cz bump` commit (CI checks the version in `.cz.yaml`), which regenerates `CHANGELOG.md` and creates a signed tag. The version and `CHANGELOG.md` belong to the maintainer.
- Markdown: follow `instructions/markdown.instructions.md` — blank lines around headings/lists/fences, language on every fence, no bare URLs.
- Skills: frontmatter follows the agentskills.io spec, plus host-specific keys such as `disable-model-invocation` where a host needs them; the description states WHAT the skill does and WHEN to use it. A skill adapted from elsewhere credits its source in two places only: `metadata.upstream` in frontmatter and an entry in the README's Credits. Keep credit lines out of the skill body, since the agent reads it on every invocation.

## Gotchas

- Skill bodies embedding markdown templates that contain code fences need 4-backtick outer fences, or the inner fence ends the outer one.

## Agent skills

### Issue tracker

GitHub Issues on `JakeTRogers/my-awesome-copilot`, via the `gh` CLI. See `docs/agents/issue-tracker.md`.

### Triage labels

The five default triage labels, each label string the same as its role name. See `docs/agents/triage-labels.md`.

### Domain docs

Single-context: one `GLOSSARY.md` and `docs/adr/` at the repo root. See `docs/agents/domain.md`.
