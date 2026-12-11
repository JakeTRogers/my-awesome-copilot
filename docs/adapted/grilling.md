---
upstream: https://github.com/mattpocock/skills
path: skills/productivity/grilling
ref: main
commit: de544d8daf3a6da0c6e55fee8b0c136bef0b1b8e
exclude:
  - 'agents/**'
---

# grilling

## Adaptations

- **Rounds go through the question tool.** The numbered inline format is kept only as a fallback, and how each question is shaped is left to the Global instructions. Why: the user answers by picking an option instead of typing replies, and the Global instructions say how to ask once for every skill.
- **A round too big for one tool call is split across consecutive calls, never capped.** Why: a frontier question left out is a decision silently deferred.
- **The paragraphs on round mechanics (reshaping the tree, facts versus decisions, when the session is done) come before both asking sections.** Why: they apply to both ways of asking, not just the inline format.
- **The inline example fence is tagged `markdown`.** Why: this repo's markdown style puts a language on every fence.
