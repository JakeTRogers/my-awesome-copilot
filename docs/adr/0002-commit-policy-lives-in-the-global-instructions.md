# Commit policy lives in the Global instructions, and skills assume them

The skills here are written for the maintainer alone, so every session that loads one has also loaded the Global instructions. Commit policy lives only there: who stages and commits a change, in which checkout, whether the commit is signed, and what the maintainer runs afterwards to fold, sign and push. A commit skill says how to commit, and takes the rest from the Global instructions. We chose this because an agent needs the policy before it knows which skill to load. The Global instructions must hold it, so a copy in a skill is always a second copy, and the copies in three skills drifted apart twice (#40, #46). The Asking rules already follow the same split.

## Considered Options

- **Skills own the policy**: the Global instructions would say only which skill to use. An agent would have to load a skill to learn whether it may commit at all, and three skills would still have to agree with each other.
- **Both, kept in step by reading**: what we did before. Each fix to one copy left another behind.
- **Skills that stand alone for other people**: each skill would carry a safe default for an agent with no policy. Nobody here reaches that default, and it would add text to every load. The repo is public as a notebook, not as a product: anyone else who installs a skill adapts it themselves.

## Consequences

A skill may name anything the Global instructions define, and does not repeat it. Read without them, a commit skill commits and never says whether the agent may. That is intended.

One exception: a skill that lands other agents' work may keep one outcome clause that restates the policy, such as implement-spec's "land its worktree on the integration branch by fast-forward, leaving no worktree behind" (#66). Without it, someone who installs the skill without the Global instructions has no step that puts that work on their branch. The clause names neither the Global instructions nor the maintainer's tools, and the skill says no more of the policy than that.

A rule that today sits only in a skill moves to the Global instructions before the skill drops it. Those live in the dotfiles repo, so such a change lands there first and the skill follows.
