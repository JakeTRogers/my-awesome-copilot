# One Claude plugin in its own marketplace, versioned by cz bump

This repo is one Claude plugin, `jtr`, rooted at the repo root, in a marketplace of its own named `my-awesome-copilot`, so its ID is `jtr@my-awesome-copilot`. That one install brings every Skill to claude.ai, Claude desktop and Claude Code, and nothing in `skills/` moves, since Claude finds each `skills/<name>/SKILL.md` on its own. `cz bump` writes the version into `.claude-plugin/plugin.json`, the only plugin manifest that holds it (the marketplace entry never does), so installed copies update at each release rather than at each commit. Copilot keeps installing Skills one at a time with `gh skill`. We chose this so that Claude's apps get every Skill from one install and stay current, while each marketplace names only the repo it lives in.

## Considered Options

- **An owner-wide marketplace**, which would also list a plugin from one of the maintainer's private repos: it would name a private repo in a public one, and a plugin whose source lives in another repo is untested on claude.ai.
- **Leaving out `version`**, so installed copies follow every commit: users would get work in progress instead of releases.

## Consequences

The names are fixed: renaming the plugin or the marketplace changes the ID and breaks every install.

The repo root is the plugin root, so it must stay clear of anything Claude loads as a plugin component. The Gotchas in `AGENTS.md` guard this.

A skill in one of the maintainer's private repos follows the same pattern: its own plugin, in a marketplace in that repo. The two plugins can't share a name, since claude.ai syncs each to Claude Code as `<plugin>@synced`.
