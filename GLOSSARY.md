# my-awesome-copilot

A personal, public notebook of the files that shape how AI coding assistants behave, kept as patterns actually in use.

## Language

**Skill**:
A reusable playbook for one kind of task, packaged as a folder with a `SKILL.md`, that an assistant loads on demand or the maintainer invokes by name. It works in each of the maintainer's hosts, and relies on the **Global instructions** being loaded with it.
_Avoid_: Prompt, prompt file, command, portable skill

**Plugin**:
The single install that brings every **Skill** in this repo to Claude's apps (claude.ai, Claude desktop and Claude Code), and keeps them current at each release. Copilot doesn't use it, and installs Skills one at a time.
_Avoid_: Bundle, package, extension

**Prompt**:
Text handed to a model as input, such as a user's request or what one agent writes for another to start from. Never a kind of file kept in this repo.
_Avoid_: Prompt file (as a repo artifact; superseded by Skill)

**Instruction**:
Always-on guidance that a host applies automatically to any file matching its `applyTo` glob. The trigger sets it apart from a Skill: an instruction loads when the file path matches, and a skill loads when the task calls for it.
_Avoid_: Rule, convention file

**Global instructions**:
The maintainer's always-on instructions, loaded into every agent session in every host. Unlike an Instruction, no file path triggers them, and this repo does not hold them.
_Avoid_: User instructions, CLAUDE.md, copilot-instructions.md

**Commit policy**:
The maintainer's rules for who stages and commits a change, in which checkout, whether the commit is signed, and what is run afterwards to fold, sign and push. It belongs to the **Global instructions**, and a **Skill** never restates it beyond one clause, kept only when the Skill must **Land** other agents' work.
_Avoid_: Commit rules, commit workflow

**Land**:
To put a worktree's work on the branch the worktree started from, the way the **Commit policy** says, leaving no worktree behind. Work that has landed is on that branch, not yet on the default branch.
_Avoid_: Merge, fast-forward, integrate (as names for landing)

**Shared repo**:
A repository where people besides the maintainer work without the **Global instructions**, public or not. Whatever a **Skill** leaves there, such as `GLOSSARY.md` or `AGENTS.md`, must make sense to them on its own.
_Avoid_: Work repo, team repo

**Question tool**:
The host's tool for putting a decision to the user as a question with selectable options and a free-text answer.
_Avoid_: Structured question tool, host's question tool, agent's question tool, ask tool

**Upstream skill**:
A skill published in another repository that an Adapted skill derives from.
_Avoid_: Source skill, original

**Adapted skill**:
A Skill in this repo that derives from an Upstream skill and carries the maintainer's deliberate changes to it. The maintainer's own skills, written here from scratch, are not Adapted skills.
_Avoid_: Vendored skill, fork

**Base**:
The exact Upstream skill version an Adapted skill was last brought in or synced from. A tag or branch name is only a label for it, since either can move.
_Avoid_: Pin, upstream version

**Adaptation**:
One deliberate change the maintainer made to an Upstream skill, together with the reason for it. Syncing with a newer Upstream skill means re-applying every Adaptation to it.
_Avoid_: Patch, customization, modification

**Adaptation record**:
The maintainer's record for one Adapted skill: where its Upstream skill lives, its Base, the upstream files it leaves out, and its Adaptations. Kept apart from the skill, so it never ships to anyone who installs the skill.
_Avoid_: Lock file, sidecar, upstream metadata
