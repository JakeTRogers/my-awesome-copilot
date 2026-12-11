# Adaptation records outside the skill, synced by per-file three-way merge

Each Adapted skill's Upstream skill, Base (resolved commit plus a readable tag or branch label), excluded upstream files, and Adaptations live in an Adaptation record at `docs/adapted/<skill>.md`, not in the skill's frontmatter. Syncing with a newer upstream runs `git merge-file` on each file, from the Base to the new upstream, and lands as an ordinary commit. We chose this for three reasons. `gh skill install` ships every file in a skill folder, so the record has to live outside it. Records kept out of frontmatter cost no tokens in any host. And history here stays linear, with signed commits and no routine merge commits.

## Considered Options

- **Tag URL in `metadata.upstream`**: what we did before. A tag can move, and a tag gives the merge no fixed Base.
- **gh's `github-*` frontmatter keys and `gh skill update`**: gh owns those keys and rewrites them when someone installs from this repo, and `gh skill update --force` overwrites local changes without merging them.
- **Vendor branch or `git subtree`**: these give git-native merge history, but they bring merge commits into a linear, signed history.
- **Patch queue (`git apply -3`)**: gives the same result as `merge-file`, plus a patch file that has to be kept current.
- **Sidecar file inside the skill folder**: ships to everyone who installs the skill.

## Consequences

Renaming an Adapted skill means moving its record too. The sync tool's check flags records whose skill folder is missing. When a merge conflicts, the new Base is written to the record straight away and the conflict markers stay in the skill. The `check-merge-conflict` pre-commit hook blocks committing until the markers are resolved.
