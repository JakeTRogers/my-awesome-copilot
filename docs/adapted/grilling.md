---
upstream: https://github.com/mattpocock/skills
path: skills/productivity/grilling
ref: v1.3.2
commit: d1478fcb140db0b93c0c8df17bcfd311844749d0
exclude:
  - 'agents/**'
---

# grilling

## Adaptations

- **Rounds go through the host's question tool.** The recommended answer is the first option, labelled "(Recommended)", followed by only the alternatives worth arguing for, and each question names its own context. The numbered inline format is kept only as a fallback. Why: the user answers by picking an option instead of typing replies, and the dialog can hide everything written before it.
- **A round too big for one tool call is split across consecutive calls, never capped.** Why: a frontier question left out is a decision silently deferred.
- **The paragraphs on round mechanics (reshaping the tree, facts versus decisions, when the session is done) come before both asking sections.** Why: they apply to both ways of asking, not just the inline format.
- **The inline example fence is tagged `markdown`.** Why: this repo's markdown style puts a language on every fence.
