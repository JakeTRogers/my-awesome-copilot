---
upstream: https://github.com/mattpocock/skills
path: skills/engineering/domain-modeling
ref: v1.3.2
commit: d1478fcb140db0b93c0c8df17bcfd311844749d0
exclude:
  - 'agents/**'
---

# domain-modeling

## Adaptations

- **Every terminology challenge and ADR offer goes to the user through the host's question tool.** This is the "Asking the user" section, the lead-in to "During the session" and the description's wording. The reading the glossary or code supports is the first option, labelled "(Recommended)", and the inline wording is kept as a fallback. Why: each move ends in a decision that belongs to the user, and the tool lays out the competing readings as choices.
- **A challenge raised during a running grilling session joins that session's current round instead of interrupting it.** Why: grilling and domain-modeling run together (grill-with-docs, improve-codebase-architecture), so their questions belong in one stream.
- **This repo's markdown style applies.** Every fence gets a language (`markdown`, `text`) and emphasis uses underscores. Why: this repo's markdown instructions.
