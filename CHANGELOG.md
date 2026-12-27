## v4.0.0 (2026-12-27)

### BREAKING CHANGE

- the promptly skill is gone. Use grilling and ask for a
prompt at the end, as docs/how-to.md shows.

### Feature

- **skills**: remove promptly skill

## v3.3.0 (2026-12-27)

### Feature

- **skills**: publish the skills as the jtr Claude plugin

## v3.2.0 (2026-12-20)

### Feature

- **skills**: land implement-spec tickets without extra round trips

## v3.1.0 (2026-12-17)

### Feature

- **skills**: sync improve-codebase-architecture with upstream main
- **skills**: sync setup-matt-pocock-skills with upstream main

### Fix

- **skills**: list closed tickets in the pr skill's Issues section
- **skills**: drop Unblock from implement-spec
- **skills**: close tracker tickets when their work is done
- **skills**: cut the detours from the GitHub tracker template

## v3.0.0 (2026-12-15)

### BREAKING CHANGE

- raw mode is gone, and the skill commits instead of
handing the change over. Global instructions that tell agents to leave
committing to the maintainer still stop it, so change those first.

### Feature

- **skills**: shrink conventional-commit and have it commit

## v2.0.0 (2026-12-14)

### BREAKING CHANGE

- the pull-request skill is gone. Uninstall it, install
pr, and run /pr instead of /pull-request.

### Feature

- show newer upstream changes with diff --ref
- **skills**: replace the pull-request skill with pr
- **skills**: keep hand-written text when the pr skill updates a PR
- **skills**: let the pr skill leave out empty sections
- **skills**: list the issues a PR closes in the pr skill
- **skills**: replace Merge Danger with Risks in the pr skill
- **skills**: import the pr skill from upstream
- **skills**: update the branch's open PR from the pull-request skill

### Refactor

- **skills**: drop the show-me credits from the pr skill

## v1.6.0 (2026-12-13)

### Feature

- **skills**: open pull requests from the pull-request skill

### Fix

- **skills**: keep unrelated staged files out of amend commits
- **skills**: drop the question trigger from fixup-plan

### Refactor

- **skills**: leave commit policy to the global instructions
- **skills**: name the question tool in commit and PR skills

## v1.5.0 (2026-12-13)

### Feature

- **skills**: fold implementers' own fixups in implement-spec

### Fix

- **skills**: commit corrections as fixups in every checkout

## v1.4.0 (2026-12-11)

### Feature

- **skills**: unblock a landed ticket's dependents in implement-spec
- **skills**: add Unblock to the GitHub tracker template
- **skills**: close completed parent issues in pull-request drafts

## v1.3.0 (2026-12-10)

### Feature

- **skills**: realign implement-spec wording with upstream
- **skills**: rework GitHub ticket handling in setup-matt-pocock-skills
- **skills**: import setup-matt-pocock-skills from upstream
- **skills**: sync implement-spec with upstream main
- **skills**: sync improve-codebase-architecture with upstream main
- **skills**: sync domain-modeling with upstream main
- **skills**: sync grilling with upstream main
- **skills**: pick architecture candidates through the question tool
- **skills**: import improve-codebase-architecture from upstream
- add sync tooling for adapted skills

### Refactor

- **skills**: leave question shaping to the global instructions
- **skills**: move upstream tracking to adaptation records

## v1.2.0 (2026-12-07)

### Feature

- **skills**: reword the last commit as an amend! fixup in worktrees
- **skills**: fold and sign fixups with gresign

### Fix

- **skills**: end worktree commits with a gresign reminder
- **skills**: land implement-spec tickets on the current branch

### Refactor

- **skills**: leave pager and tag rules to the global setup

## v1.1.0 (2026-12-07)

### Feature

- **skills**: rewrite pull-request body around why and behavior

### Fix

- **skills**: tighten conventional-commit grouping and typing

## v1.0.2 (2026-11-29)

### Fix

- **skills**: realign implement-spec with upstream wording
- **skills**: keep grilling guidance host-agnostic
- **skills**: keep domain-modeling attribution out of skill body
- **skills**: keep attribution credits out of skill bodies

## v1.0.1 (2026-11-28)

### Fix

- **skills**: close tickets by commit footer in implement-spec
- **skills**: say when a commit footer uses Closes or Refs

## v1.0.0 (2026-11-27)

### Feature

- **skills**: add domain-modeling that asks through the question tool
- **skills**: add grilling that asks rounds with the question tool
- **skills**: add implement-spec that lands work by fast-forward
- **skills**: remove repo-context skill
- **agents**: remove the superseded Copilot custom agents
- set up issue tracker, triage labels, and domain docs for skills

### Fix

- **skills**: fetch PR-level review feedback once
- **skills**: let commit skills commit unsigned inside worktrees
- remove stale prompt-file and meta-skill references
- let agents commit unsigned inside worktrees

### Refactor

- drop CLAUDE.md pointer now that AGENTS.md loads directly

## v0.11.1 (2026-11-17)

### Fix

- **skills**: address PR review comments one fixup at a time

## v0.11.0 (2026-10-29)

### Feature

- **skills**: add Promptly prompt-engineering skill
- **skills**: add Not So Fast devil's advocate skill

## v0.10.1 (2026-09-29)

### Fix

- **skills**: read PR drafts with --body-file

## v0.10.0 (2026-09-26)

### Feature

- **skills**: hand off pull-request drafts to gh pr create --editor
- **skills**: add amend and raw modes to conventional-commit

### Fix

- **skills**: replace ineffective PAGER=cat with git --no-pager
- **skills**: support unstaged conventional-commit workflow
- **skills**: force conventional-commit message output format to fenced markdown block

## v0.9.0 (2026-09-19)

### Feature

- **skills**: migrate deprecated pull-request prompt to a skill
- **skill**: migrate deprecated prompt guidance into conventional-commit skill

## v0.8.0 (2026-09-07)

### Feature

- **promptly**: update w/ inspiration from Matt Pocock grilling skill

## v0.7.2 (2026-08-09)

### Fix

- add pager guidance for git/gh commands in prompts & skills

## v0.7.1 (2026-07-23)

### Fix

- **promptly**: streamline Promptly handoffs and tools

## v0.7.0 (2026-07-23)

### Feature

- remove make-skill-template infavor of local anthropic skill-creator
- **skills**: add repo-context skill and generate AGENTS.md
- **skills**: add fixup-plan skill for mapping changes to branch commits

### Fix

- **prompts**: align commit rules across skill, prompt, and ccm wrapper
- **skills**: repair broken fence and restructure validate-pr-review-comments

## v0.6.0 (2026-07-05)

### Feature

- **skills**: add validate-pr-review-comments skill

## v0.5.1 (2026-06-14)

### Fix

- **prompt**: replace deprecated gpt 4.1 with gpt 5.4-mini

## v0.5.0 (2026-04-12)

### Feature

- **skills**: add a Conventional Commit skill for use by GitHub CLI
- **agents**: update agent config and handoffs for Maestro orchestration
- **agents**: add initial agent markdown files for architect, auditor, chronicler, coder, maestro, researcher, tester

## v0.4.0 (2026-03-08)

### Feature

- **agents**: add target property and clarify question loop logic in promptly.agent.md
- **prompts**: update pull-request prompt to add agent, argument-hint, and clarify instructions
- **prompts**: clarify instructions, update description, and expand tool list in conventional-commit prompt

## v0.3.0 (2026-02-17)

### Feature

- **agents**: add vscode/askQuestions tool and Open in Editor handoff to promptly agent

## v0.2.0 (2026-02-15)

### Feature

- **agents**: update promptly to use GPT-5 mini and add handoff to Plan agent

### Fix

- **instructions**: remove unnecessary code block language identifiers and extra markdown fences from markdown instructions

## v0.1.0 (2026-02-01)

### Feature

- **instructions**: add shell scripting guidelines and example script
- **instructions**: add python.instructions.md for Python coding conventions and guidelines
- **instructions**: add markdown.instructions.md for strict markdown formatting standards
- **instructions**: add go.instructions.md for idiomatic Go coding standards and best practices
- **prompts**: add pull-request.prompt.md for PR title and body generation workflow
- **prompts**: add conventional-commit.prompt.md for commit message workflow
- **agents**: add promptly.agent.md for prompt engineering chat mode
