# The maintainer's recipes for working on this repo. Run `just` to list them.
#   https://just.systems/man/en/

# Every recipe runs from this directory, wherever `just` is started, and hands
# its arguments to the command as they were given, quotes and globs included.
set shell := ["bash", "-euo", "pipefail", "-c"]
set positional-arguments

# List the recipes
default:
    @{{ just_executable() }} --list --unsorted

# Run every check, as AGENTS.md's Verify step does
[group('checks')]
lint:
    pre-commit run --all-files

# Run the sync_upstream.py tests
[group('checks')]
test:
    python3 -m unittest discover -s scripts/tests

# Report which Adapted skills have upstream changes, e.g. `just sync-check --ref main`
[group('sync')]
sync-check *args:
    python3 scripts/sync_upstream.py check "$@"

# Show what upstream changed since the Base, e.g. `just sync-diff pr --ref main`
[group('sync')]
sync-diff *args:
    python3 scripts/sync_upstream.py diff "$@"

# Three-way merge upstream changes into Adapted skills, e.g. `just sync-update pr` or `just sync-update --all`
[group('sync')]
sync-update *args:
    python3 scripts/sync_upstream.py update "$@"

# Diff upstream at the Base against an Adapted skill, showing its Adaptations, e.g. `just sync-compare pr`
[group('sync')]
sync-compare *args:
    python3 scripts/sync_upstream.py compare "$@"

# Copy an upstream skill verbatim and record its Base, e.g. `just sync-import owner/repo skills/name --exclude 'agents/**'`
[group('sync')]
sync-import *args:
    python3 scripts/sync_upstream.py import "$@"

# Record the Base of a skill already adapted here, e.g. `just sync-adopt name owner/repo skills/name --ref v1.0.0`
[group('sync')]
sync-adopt *args:
    python3 scripts/sync_upstream.py adopt "$@"
