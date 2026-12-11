---
name: sync-upstream
description: Check, import, adopt or update Adapted skills against their Upstream skills, re-applying each skill's Adaptations when an update conflicts.
disable-model-invocation: true
---

`GLOSSARY.md` defines **Adapted skill**, **Upstream skill**, **Base**, **Adaptation** and **Adaptation record**. `docs/adr/0001-adaptation-records-and-merge-file-sync.md` explains why the tooling is built this way.

`scripts/sync_upstream.py` does the mechanical work: fetching upstream, writing files, merging and keeping the record's Base current. Run it with `--help` for flags. This skill makes every judgement call. Run the branch the user asked for.

## Check

Run `python3 scripts/sync_upstream.py check`, adding `--ref <branch|tag>` when the user wants unreleased upstream changes. Relay every line.

## Import

1. Run `python3 scripts/sync_upstream.py import <owner/repo> <path-in-repo> --exclude 'agents/**'`, adding `--ref` when the user named a version. Upstream `agents/` folders hold other hosts' display files, so they stay excluded unless the user wants them.
2. Add the skill to the README's Credits list, with no version.
3. Commit the import exactly as upstream shipped it, along with the record, `NOTICE` and README, before any Adaptation. Use the `conventional-commit` skill.
4. Each Adaptation then lands as its own commit, together with its bullet in the record's Adaptations list.

## Adopt

Adopt backfills a record for a skill that was adapted here before records existed.

1. Run `python3 scripts/sync_upstream.py adopt <name> <owner/repo> <path-in-repo> --ref <version it was adapted from> --exclude 'agents/**'`.
2. Run `python3 scripts/sync_upstream.py compare <name>`. Every hunk is an Adaptation. Read `git log -- skills/<name>` for the reason behind each one.
3. Draft the Adaptations list. Write one bullet per intent, with what changed and then why, and group hunks that serve the same intent. Put the draft to the user for approval.
4. Remove `metadata.upstream` from the skill's frontmatter, since the record replaces it.

## Update

1. Run `python3 scripts/sync_upstream.py update <name>…` (or `--all`, adding `--ref` when asked). Exit 1 means it left conflict markers. In either case the record already holds the new Base.
2. Resolve every conflict. The record's Adaptations list is the spec, so re-apply each Adaptation's intent on top of upstream's new text:
   - The markers show `adapted` (ours), then `|||||||` the old Base, then `upstream <ref>` (the new upstream). Run `python3 scripts/sync_upstream.py diff <name>` to see everything upstream changed. Read `git log -- skills/<name>` when an Adaptation's reason is unclear.
   - When upstream now does what an Adaptation did, take upstream's wording and retire that Adaptation.
   - A marker block with one empty side is a delete conflict. Keep the deletion when an Adaptation drops the file, and take upstream's side otherwise.
3. Review the files that merged cleanly too. Upstream wording can undo an Adaptation's intent without touching its lines.
4. Run `python3 scripts/sync_upstream.py compare <name>`. Every hunk should now serve an Adaptation. Show the user each file's hunks, labelled with the Adaptation they serve, and ask them to approve or redirect that file. A hunk that serves no Adaptation is either drift to fix or a new Adaptation to record.
5. Update the record's Adaptations list: retire what upstream absorbed and add what the user approved.
6. Commit each skill on its own: its folder and its record, using the `conventional-commit` skill.

The update is done when `grep -rn '^<<<<<<< ' skills/<name>` finds nothing, the user has approved every changed file, and the Adaptations list matches `compare`.

To back out a conflicted update, run `git restore skills/<name> docs/adapted/<name>.md`, then `git clean -n skills/<name>` to list any files upstream added. Delete them once the user agrees.
