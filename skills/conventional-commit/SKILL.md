---
name: conventional-commit
description: 'Draft Conventional Commit messages from local Git changes. Use when writing a commit message, amending or rewording a commit, splitting or staging changes into commits, or choosing a Conventional Commit type. Not for committing fixups (use fixup-plan) or pull request text (use pull-request).'
---

# Conventional Commit

## Purpose

Draft Conventional Commit messages and get each one committed: outside a worktree the user reviews and edits it in their own `git commit` editor; in a worktree you commit it yourself (see Constraints).

## Constraints

- First check whether you are in a worktree: one whose top level sits under `<repo root>/.worktrees/`. Any other checkout, including a linked worktree elsewhere, counts as outside. This prints which:

  ```bash
  case "$(git rev-parse --show-toplevel)/" in
    "$(dirname "$(git rev-parse --path-format=absolute --git-common-dir)")/.worktrees/"*) echo worktree ;;
    *) echo outside ;;
  esac
  ```

- **Corrections** you make to a commit already on the branch belong to the **fixup-plan** skill, which commits them unsigned in any checkout. This skill only drafts the new message of an `amend!` fixup, in raw mode, for the skill that commits it. An amend or reword the user asks for stays here, under the rules below.
- **Outside a worktree**, for new changes and for an amend or reword the user asks for, run only read-only commands: `git status`, `git diff`, `git log`, `git show`, and `git config` lookups. Changing the index, working tree, or history (`git add`, `git commit`, `git stash`, `git restore`, `git reset`) is left to the user, who signs commits with a hardware key outside a worktree and edits every message before committing.
- **In a worktree**, also stage and commit with the drafted message, unsigned: `git commit -F <message-file>`. In Amend mode, the file starts with the line `amend! <target's subject>` and a blank line, then the complete message, and the commit takes its form from the table in step 6. The user's `gresign` folds and signs the branch after it lands. Raw mode, or a prompt that supplies the context or says not to run commands (step 1), stays read-only, as outside a worktree: the caller commits with the returned message.
- **Amend mode in a worktree** never rewrites a commit: commit the drafted message as an `amend!` fixup of the target, which `gresign` folds in.

## Workflow

### 1. Gather context

Run these at the start of every invocation, even if they ran earlier in the session:

```bash
git status --untracked-files=all
git diff --cached --stat
git diff --stat
git log --no-merges --format=%s -30 --author="$(git config user.name)" --invert-grep --grep='^bump:'
```

Then run `git diff --cached`.

- If the prompt already provides git status and diff output (for example, from a wrapper script) or says not to run commands, use the provided context and run no commands in any step.

### 2. Select the mode

Use the first row that matches:

| # | Condition | Mode |
|---|-----------|------|
| 1 | `git status` lists unmerged paths | Stop: resolve conflicts first |
| 2 | `git status` reports a merge, cherry-pick, or revert in progress (a rebase in progress does not count) | Stop: keep the message git prepared |
| 3 | The request is to amend or reword a commit, or for the new message of an `amend!` fixup | Amend |
| 4 | The user asks to split or group all changes, including staged ones | Group (all changes) |
| 5 | The staged diff is non-empty | Staged |
| 6 | There are unstaged or untracked changes | Group (unstaged and untracked) |
| 7 | `git status` shows a clean working tree | Stop: nothing to commit |

- **Staged:** the staged diff is authoritative; ignore unstaged and untracked changes. If the staged changes match a group you proposed earlier in this conversation, reuse that group's message verbatim.
- **Amend:** the target is the commit the request names, or else the last commit that is not a `fixup!`, `squash!`, or `amend!` commit; that last commit is HEAD unless earlier corrections sit on top of it. Its subject is the one an `amend!` fixup names. The message must describe everything the target will contain once its fixups are folded in, plus the staged changes: all of them, unless the request says which paths belong to the target or that none do, as a request to reword only the message does. Also run these, with `target=<sha>` as the first line when the request names a commit:

  ```bash
  target=$(git log -1 --format=%H --invert-grep --grep='^fixup! ' --grep='^squash! ' --grep='^amend! ')
  git show "$target"
  git log --format='%h %s' "${target}..HEAD"
  ```

  Then `git show` each listed commit whose subject is the target's subject prefixed with `fixup!`, `squash!`, or `amend!`. Leave the other listed commits out of the message: they are separate commits, or correct one. Step 1's `git diff --cached` covers the staged changes. The current message is the body of the newest `amend!` commit for the target, or else the target's own message. Treat it as a draft: keep what is accurate and correct the rest.
- **Group:** also run `git diff` (for all changes, `git diff HEAD --stat` and `git diff HEAD`), read untracked files whose contents affect grouping or the message, then follow step 3.

### 3. Group changes

Group mode only:

1. Make each commit one purpose, the kind a single header can state. Keep everything that purpose touches in that commit: a feature with its tests and docs, or a version moved in lockstep across manifest, CI, and dev container. Split changes whose purposes differ; when one builds on another, such as code that needs a toolchain bump, commit the prerequisite first. Every commit must leave the repository working.
2. Include untracked files; `git diff` does not show them.
3. When one file holds changes for more than one group, stage it with `git add -p -- <shell-quoted-file>` and name the hunks that belong to each group by their `@@` header or enclosing function.
4. If the grouping is genuinely ambiguous, ask one focused question through the question tool before producing commands. If you cannot ask, pick the split you judge best and state that assumption in one line.

### 4. Classify

**Type.** Decide in order:

1. If the change modifies code beyond comments (source, scripts, or AI instruction files such as prompts, skills, custom agent definitions, and `*.instructions.md`), or makes the build ship something new to users (a new platform, architecture, or artifact), classify by effect (`feat`, `fix`, `perf`, `style`, `refactor`), not by file extension. Tests, docs, and dependency changes that accompany the code do not change its type. `AGENTS.md`, `CLAUDE.md`, and the docs they point to are repository context rather than instruction files: classify them under rule 2.
2. Otherwise, use the category of the primary change:
   - `test`: tests only
   - `docs`: documentation, such as READMEs, guides, code comments, and repository context for agents
   - `build`: build system, packaging, dependency manifests and lockfiles, dev containers, and repository tooling config such as `.gitignore`, `.editorconfig`, linter and formatter config, and release config (`.cz.yaml`)
   - `ci`: CI workflows, git and pre-commit hooks, Dependabot or Renovate config, and version bumps inside any of these

Never use `chore`. Mark a change as breaking only when existing users or consumers must change something: add `!` before the colon and a `BREAKING CHANGE: <what breaks and how to migrate>` footer.

**Scope.** Optional; at most one. Prefer the scope recent history uses for that area; omit it when the change spans several areas.

### 5. Write the message

- **Header:** `type(scope): description`, with `!` before the colon for breaking changes.
  - Keep the whole line at 72 characters or fewer; aim for 60.
  - State the primary purpose, not the files touched.
- **Body:** write one whenever a reviewer would ask why, or the commit makes more than one notable change; leave it out only when the header says everything. Separate it from the header, and its paragraphs from each other, with a blank line; wrap at 72 characters.
  - When the motivation or the bug is not obvious from the diff, open with a short prose paragraph saying why.
  - Then list the notable changes as `- ` bullets in the header's style (imperative, lowercase, no trailing period): one distinct change each, grouped by behavior rather than by file. Each bullet adds something the header and prose have not already said.
  - Start no line with `#`: git strips those lines as comments.
- **Footer:** only `BREAKING CHANGE:` and issue references. Use `Closes #123` when the commit completes the issue, so the PR that merges it closes the issue, and `Refs: #123` when it only contributes to it. Take issue numbers only from the user, the branch name, or the diff; never invent them. Never add `Co-authored-by`, `Signed-off-by`, or tool attribution trailers; GPG signing is not a sign-off.

### 6. Output

Use raw mode when the invoking prompt asks for it, for example a script that passes the output to `git commit -F`. Otherwise, use chat mode.

#### Chat mode

- **Staged, and Amend in a worktree:** output exactly one `text` fenced block containing the complete message: header, body, and footer. Output nothing else, except the commit line below and at most one line after the block, starting with `Note:`, when:
  - the staged changes look like more than one logical change, or
  - a path has both staged and unstaged changes.
- **Amend outside a worktree:** output exactly one `bash` fenced block that writes the message to a file and opens the user's editor on it, as in the example below, so the user adjusts the message before committing. Output nothing else, except at most one `Note:` line after the block, for the cases above or when the target is already pushed (`git log -1 --format=%h <target> --not --remotes` prints nothing), so the reword needs a force push.
  - When the target is HEAD, the file holds the complete message, and the block commits it with `git commit --amend -e -F "$MSG_FILE"`.
  - Otherwise, the file starts with the line `amend! <target's subject>` and a blank line, then the complete message, and the block commits it with `git commit -e -F "$MSG_FILE"`. `gresign` folds it into the target.
  - Either commit command takes its form from the table below.
  - Use `COMMIT_MSG` as the heredoc delimiter, appending `_1`, `_2`, and so on until no line of the message equals it.
  - Start each command line with one space, so shells that skip space-prefixed commands keep the message out of history. Leave the message and the closing delimiter unindented.
- **Group:** for each group, in order:
  1. One line: `Commit <n> of <total>: <why these changes belong together>`, naming any partial-file hunks.
  2. One `bash` fenced block with the staging commands: `git add -- <shell-quoted-path>...` for whole files and `git add -p -- <shell-quoted-file>` for selected hunks. Shell-quote every path as one argument using POSIX single-quote escaping, including paths without whitespace. When grouping all changes and the index is not empty, start Commit 1's block with `git restore --staged -- :/`.
  3. One `text` fenced block with the complete message.

  In a worktree, run each group's staging commands and commit it unsigned before staging the next group.
- **Commit line:** after committing in a worktree, end with one line naming every commit you made: `Committed <short-sha>[, <short-sha>...] unsigned; gresign folds and signs them once the branch lands.`
- **Stop:** one sentence stating the reason.

#### Amend commit forms

An Amend-mode commit takes only what belongs to the target, whether you commit it or hand it over. Add to the command:

| What belongs to the target | `amend!` commit | `git commit --amend` on HEAD |
| --- | --- | --- |
| Nothing: the correction is message-only | `--allow-empty --only` | `--only` |
| Everything staged | nothing, so it takes exactly what is staged | the same |
| Some of the staged files | `-- <shell-quoted-path>...` at the end, naming those files, and both paths of a rename | the same |

Naming a file commits it as it is in the working tree. When a file you would name also has unstaged edits, ask the user through the question tool before unstaging the files that don't belong, then commit the index without naming any. In a command you hand over, the unstaging is the block's first line: `git restore --staged -- <shell-quoted-path>...`.

#### Raw mode

- Output the complete message as plain text: no fences, labels, notes, or commentary.
- Only Staged and Amend modes produce a message. In any other mode, or when no message can be drafted, output exactly one line: `NO_COMMIT_MESSAGE: <short reason>`.

#### Examples

Staged mode, chat mode:

````markdown
```text
fix(parser): handle empty quoted values

Older exporters write "" for unset fields, and the parser rejected
those files as missing required values.

- treat "" as an empty string instead of a missing value
- add regression tests for empty and whitespace-only values
```
````

Group mode, chat mode:

````markdown
Commit 1 of 2: the empty-value fix and its regression test; in `src/parser.py`, stage only the hunk in `parse_quoted()`.

```bash
git add -- 'tests/test_parser.py'
git add -p -- 'src/parser.py'
```

```text
fix(parser): handle empty quoted values

Older exporters write "" for unset fields, and the parser rejected
those files as missing required values.

- treat "" as an empty string instead of a missing value
- add regression tests for empty and whitespace-only values
```

Commit 2 of 2: the remaining `src/parser.py` hunk renames an internal helper and is independent of the fix.

```bash
git add -- 'src/parser.py'
```

```text
refactor(parser): rename tokenize helper to split_tokens
```
````

Amend mode outside a worktree, target is HEAD, everything staged belongs to it, chat mode:

````markdown
```bash
 MSG_FILE=$(git rev-parse --git-path AMEND_EDITMSG)
 cat >| "$MSG_FILE" <<'COMMIT_MSG'
fix(parser): handle empty quoted values

Older exporters write "" for unset fields, and the parser rejected
those files as missing required values.

- treat "" as an empty string instead of a missing value
- add regression tests for empty and whitespace-only values
COMMIT_MSG
 git commit --amend -e -F "$MSG_FILE"
```
````
