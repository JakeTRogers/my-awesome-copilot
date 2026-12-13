---
name: fixup-plan
description: 'Commit corrections to existing branch commits as unsigned fixup! or amend! commits, one per target. Use when a change or a new message corrects a commit already on the branch, when asked which commit a change belongs to, or after implementing review feedback. Not for an amend or reword the user asks for (use conventional-commit).'
---

# Fixup Plan

## Purpose

Given corrections to commits on a feature branch (uncommitted changes, a commit message that is wrong, or both), determine which existing on-branch commit each one logically belongs to, and commit one fixup per target. This mirrors an interactive fixup helper: blame the changed lines, match them to on-branch commits, group files by target, and commit each group as a fixup.

## Constraints

- Commit each group yourself, unsigned, in any checkout: a `fixup!` commit, or an `amend!` commit when the target's message must change too (step 4).
- Stop at the commits. The next autosquash rebase folds them; the user's `gresign` is one, and it also signs.
- Never target a `fixup!`, `squash!`, or `amend!` commit — always target the original commit.

## Workflow

### 1. Establish the branch context

Find the merge-base with the base branch and list the on-branch commits, excluding autosquash commits:

```bash
base_branch=$(gh pr view --json baseRefName -q .baseRefName 2>/dev/null || git symbolic-ref refs/remotes/origin/HEAD | sed 's@^refs/remotes/origin/@@')
merge_base=$(git merge-base HEAD "origin/${base_branch}")
git log --format='%h %s' --grep='^fixup! ' --grep='^squash! ' --grep='^amend! ' --invert-grep "${merge_base}..HEAD"
```

If there are no on-branch commits, stop: there is nothing to fixup, so recommend a normal new commit instead.

### 2. Map each change to a target commit

A message-only correction has no change to map: its target is the on-branch commit whose message is wrong. Go to step 4.

For each changed file (`git status --short`, `git diff HEAD`). Diff against `HEAD`, not the index: plain `git diff` misses anything already staged, and its old-side line numbers would not match a blame of `HEAD`.

1. Prefer blame of the changed lines: for each modified hunk, run `git blame HEAD -L <start>,<end> -- <file>` using the old-side line numbers from `git diff -U0 HEAD`, and keep only commits that appear in the `${merge_base}..HEAD` list. The commit that last materially touched the changed lines is the default target. If blame lands on a pre-branch commit instead, the change edits base-branch code — check the file's on-branch history before declaring it new work.
2. For added-only hunks (no old-side lines), blame the immediately surrounding context lines instead — the commit that owns the enclosing code is usually the right target.
3. Fall back to file history when blame is still inconclusive (e.g. moved code): `git log --format='%h %s' "${merge_base}..HEAD" -- <file>`. A single on-branch commit touching the file is an automatic target.
4. New/untracked files have no fixup target by default; assign them to the on-branch commit that introduced the feature they extend, or recommend a standalone commit if they are genuinely independent.
5. Renamed files: analyze history under the old path, but stage both old and new paths together in the same fixup.

### 3. Classify the outcome

- **Single commit on branch** — one fixup at the end is enough; no per-file analysis needed.
- **Multiple commits, clean mapping** — group files (or hunks) by target commit, one fixup per target.
- **Ambiguous mapping** — name the candidate targets and ask the user to choose before committing that group.
- **Genuinely new work** — recommend a standalone conventional commit instead of a fixup.

### 4. Commit the fixups

Commit each group in turn. Stage its files, then name them in the commit too, which keeps anything else the user has staged out of it:

```bash
git add src/parser.go src/parser_test.go
git -c commit.gpgsign=false commit --fixup a1b2c3d -- src/parser.go src/parser_test.go

git add cmd/root.go
git -c commit.gpgsign=false commit --fixup e4f5a6b -- cmd/root.go
```

When one file's hunks belong to different targets, stage only the current target's hunks: write them to a patch file and run `git apply --cached <patch>`. `git add -p` needs an interactive terminal. Commit without naming the file, which would take all its hunks. That commits the whole index, so if it holds changes outside the group, ask the user through the question tool before unstaging them.

When the target's message does not describe the folded commit, commit an `amend!` instead of a `fixup!`; it replaces the message as it folds:

1. Stage the group as above. A message-only correction stages nothing.
2. Call the `conventional-commit` skill in raw mode for the target's complete new message. Give it the target's SHA and the staged paths that belong to the target (none for a message-only correction), so the message leaves out anything else that is staged.
3. Write a message file: the line `amend! <target's subject>`, a blank line, then that message. The file carries the prefix because `git commit --fixup=amend:<sha>` refuses `-F` and `-m`.
4. Commit with that file, naming the group's paths as above. For a message-only correction, replace `-- <paths>` with `--allow-empty --only`, which commits nothing from the index.

```bash
msg_file=$(git rev-parse --git-path AMEND_EDITMSG)
{
  git log -1 --format='amend! %s%n' a1b2c3d
  cat <<'COMMIT_MSG'
feat(parser): add array and map support

- parse nested arrays and maps
COMMIT_MSG
} >| "$msg_file"
git -c commit.gpgsign=false commit -F "$msg_file" -- src/parser.go
```

Done when every mapped group is a `fixup!` or `amend!` commit and only the unmapped changes remain in the working tree.

### 5. Report

Report each fixup with the evidence for its target and, for an `amend!`, why the message changed, then the command that folds them in:

```text
f1e2d3c fixup! feat(parser): add array support  -> a1b2c3d
  - src/parser.go        (blame: lines 40-55 introduced by a1b2c3d)
  - src/parser_test.go   (only on-branch commit touching file)
9a8b7c6 fixup! fix(cli): handle empty input     -> e4f5a6b
  - cmd/root.go          (blame: lines 12-14)
Fold and sign with: gresign
```

## Gotchas

- Blame the **pre-image** of changed lines: pass `HEAD` explicitly (`git blame HEAD -L <start>,<end> -- <file>`) and use the old-side line numbers from `git diff -U0 HEAD`. Blaming the working tree (no revision) attributes modified lines to "Not Committed Yet".
- Blame can land on an existing `fixup!` or `amend!` commit already on the branch (they are hidden from the target list but still exist in history). Redirect to the commit it amends — match the subject after the `fixup! ` or `amend! ` prefix — and target that instead.
- `git symbolic-ref refs/remotes/origin/HEAD` fails when `origin/HEAD` is unset (common in older clones) or there is no remote. Fix with `git remote set-head origin --auto`, or fall back to the local `main`/`master` branch.
- `git log -L <start>,<end>:<file>` is a useful cross-check for line-range history but can be slow on large files — prefer targeted `git blame -L`.
- If the base branch is not available locally, `git fetch origin <base-branch>` first.
- If the working tree mixes fixup-bound changes with unrelated user-owned edits, list the unrelated files separately and leave them uncommitted.
