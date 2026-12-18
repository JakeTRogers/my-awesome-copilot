# scripts

Repo maintenance tooling. None of it ships with an installed skill.

## sync_upstream.py

Keeps Adapted skills in step with their Upstream skills. Each Adapted skill has an Adaptation record in [`docs/adapted/`](../docs/adapted/) that names its upstream repo and Base, and lists what was changed and why. [`GLOSSARY.md`](../GLOSSARY.md) defines these terms.

It needs Python 3.9 or later, git 2.35 or later and network access, with no third-party packages. Run it from the repo root:

```bash
# What did I change from upstream?
python3 scripts/sync_upstream.py compare pr

# Has upstream changed since?
python3 scripts/sync_upstream.py check

# What has upstream changed on main since my Base?
python3 scripts/sync_upstream.py diff setup-matt-pocock-skills --ref main
```

| Command | What it does | Changes the repo |
| --- | --- | --- |
| `compare <skill>` | Diffs the upstream skill at the Base against the Adapted skill | No |
| `check [<skill>…]` | Reports which skills have upstream changes | No |
| `diff <skill> --ref <ref>` | Shows what upstream changed from the Base to `<ref>` | No |
| `diff <skill>` | After an `update`, shows what upstream changed from the committed Base to the new one | No |
| `update <skill>…` or `update --all` | Three-way merges upstream changes into the skill and moves its Base | Yes |
| `import <owner/repo> <path>` | Copies an upstream skill verbatim and records its Base | Yes |
| `adopt <name> <owner/repo> <path> --ref <ref>` | Records the Base of a skill already adapted here | Yes |

Each command lists its flags with `--help`. Run `just` anywhere in the repo to list a `sync-*` recipe for each command.

### Which upstream version

Without `--ref`, `check`, `update` and `import` use the highest version tag. Some records track `main`, and for those a plain `check` only says the Base is already past that tag. To see newer upstream commits, name the branch. `check` lists the changed files, and `diff` shows the changes:

```bash
python3 scripts/sync_upstream.py check --ref main
python3 scripts/sync_upstream.py diff setup-matt-pocock-skills --ref main
```

An update records the ref it used, so `update --all --ref main` also moves skills that track a tag over to `main`.

### Updating a skill

`update` exits 1 when it leaves conflict markers in a skill, and 2 on an error. Resolving a conflict means re-applying the Adaptations, which takes judgement. The [`/sync-upstream` skill](../.claude/skills/sync-upstream/SKILL.md) has the full procedure, including how to back out. [ADR 0001](../docs/adr/0001-adaptation-records-and-merge-file-sync.md) explains why syncing works this way.

Upstream repos are cached in `~/.cache/my-awesome-copilot/upstream` (under `XDG_CACHE_HOME` if set). `SYNC_UPSTREAM_CACHE` overrides the location.

## Tests

```bash
python3 -m unittest discover -s scripts/tests
```

pre-commit runs them when anything under `scripts/` changes.
