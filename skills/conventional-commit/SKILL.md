---
name: conventional-commit
description: Use when committing, amending, or writing a commit message.
---

# Conventional commit

Commit what is staged or, if nothing is, all changes. Don't test or edit them. Stop if `git status` shows a merge, cherry-pick or revert in progress. One purpose per commit: a refactor stands alone, but a feature or version bump stays whole, across tools, tests, docs and CI.

- Type and scope as in recent commits to the same files, but never `chore`: use `build` or `ci`.
- Wrap every line at 72 characters.
- Body, only for what the header leaves out: the need for the change (for a bug, its cause), then further changes as bullets like `- reject empty names`, by behavior, not by file.
- If users must adapt: `!` and a `BREAKING CHANGE:` footer.
- If given an issue: `Closes #n`, or `Refs: #n` if unfinished.

Reply with each commit's short SHA and header.
