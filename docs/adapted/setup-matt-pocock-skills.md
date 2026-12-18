---
upstream: https://github.com/mattpocock/skills
path: skills/engineering/setup-matt-pocock-skills
ref: main
commit: de544d8daf3a6da0c6e55fee8b0c136bef0b1b8e
exclude:
  - 'agents/**'
---

# setup-matt-pocock-skills

## Adaptations

- **The GitHub tracker template's Close names the branch that holds a code ticket's work, rather than a commit, and wayfinding's Resolve closes as in Close.** Why: a ticket closes as soon as its work is done, often days before its branch's PR merges, and the maintainer shares these repos with colleagues, so one who sees a closed blocker needs to know its work may not be on the default branch yet. A rebase or squash merge can change a commit's SHA before then.
- **The GitHub tracker template drops the paragraph that keeps issues out of `mattpocock/skills` and out of a fork's upstream parent.** Why: the maintainer doesn't run these skills in forks of other people's projects.
- **The GitHub tracker template drops the "Pull requests as a triage surface" section, keeping only its note that issues and PRs share one number space, and that note reads a bare `#<n>` with one command.** `SKILL.md` now says only the GitLab template carries the flag. Where upstream tries `gh pr view <n>` and falls back to `gh issue view <n>`, the note reads either with `gh issue view <n> --json number,title,body,labels,comments,url`, where a PR's `url` has `/pull/` in it, then reads a PR's reviews with `gh pr view <n> --json number,title,body,comments,reviews`. Why: the maintainer never treats PRs as requests, and a bare `#<n>` in a commit, such as a squash-merge's PR number, still needs resolving. `gh issue view` also reads a PR, so one command covers both and shows the comments, while upstream's first command fails on an issue and neither of its commands shows comments. The PR command matches the Global instructions and the dotfiles hook that refuses `gh pr view --comments` without `--json`.
- **The GitHub tracker template drops upstream's "Older `gh`" fallbacks.** **Make an issue a sub-issue of a parent** and **Blocking** lose their `(gh 2.94+)` notes and their `gh api` forms for an older `gh`. Why: no `gh` older than 2.94 has turned up since the maintainer's Dev containers began installing it through the `github-cli` feature, yet agents kept reaching for the longer `gh api` forms on a current `gh`.
- **The GitHub tracker template writes issue and comment bodies with `--body-file <file>`, not `--body "..."`.** **Create an issue**, **Comment on an issue**, **Close** and wayfinding's **Resolve** take a body file, and **Create an issue** says to write it outside the repo first, in place of upstream's heredoc. Why: inside double quotes the shell runs any backticks in the body as commands, and Markdown bodies are full of them.
- **The GitHub tracker template's List issues passes `--limit 200`.** Why: `gh issue list` stops at 30 without saying so, and the maintainer's repos have had more than 30 issues open at once.
- **The GitHub tracker template says where to run `gh`, in place of upstream's line about inferring the repo from `git remote -v`.** It says to run `gh` from inside the clone and give a body file by its absolute path. Anywhere else, `gh` needs `-R <owner>/<repo>`, and `gh api`, which has no `-R`, needs `GH_REPO=<owner>/<repo>` in its environment. Why: agents changed to a scratch directory to use a body file there, and `gh` failed with "not a git repository", since upstream's line says only that `gh` finds the repo inside a clone.
- **The GitHub tracker template's Count open blockers uses `{owner}/{repo}`, as Frontier query does.** Upstream writes `<owner>/<repo>`, for the agent to fill in. Why: `gh api` fills in `{owner}/{repo}` itself, from the clone or from `GH_REPO`, so the command runs as written.
