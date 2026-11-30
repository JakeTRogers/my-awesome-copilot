---
name: grilling
description: Grill the user relentlessly about a plan, decision, or idea. Use when the user wants to stress-test their thinking, or uses any 'grill' trigger phrases.
metadata:
  upstream: 'https://github.com/mattpocock/skills/tree/v1.3.2/skills/productivity/grilling'
---

Interview the user relentlessly until you reach a shared understanding. Map this as a **design tree**: every decision branches into the decisions that hang off it.

Work the tree in **rounds**. The **frontier** is every decision whose prerequisites are already settled: the questions you can ask _now_ without guessing at answers you haven't heard yet. Ask the whole frontier in one round, giving your recommended answer to each question. Then wait for the user's answers before the next round.

Each round the user answers reshapes the tree: settled decisions push the frontier outward and unblock questions that depended on them. Recompute the frontier and ask the next round. A question whose answer depends on another question still open in this round belongs to a _later_ round, not this one.

Finding _facts_ is your job, never the user's. When a frontier question needs a fact from the environment (filesystem, tools, etc.), dispatch a sub-agent with a fresh context window to find it; don't ask the user for anything you could look up yourself. Don't block on it: a running exploration is an unsettled prerequisite, so only the questions downstream of it wait for the sub-agent to report; ask the rest of the frontier now. The _decisions_ are the user's: put each to them and wait.

The session is done when the frontier is empty: every branch of the design tree visited, nothing left silently assumed. Do not act on it until the user confirms you have reached a shared understanding.

## Asking a round with the question tool

Use the structured question tool in your tool list, within its per-call limits. Shape each question for the tool:

- Make the recommended answer the **first option**, its label ending in "(Recommended)". Choosing it accepts the recommendation, the way "yes" does inline.
- Follow it with the real alternatives you weighed. Question tools add a free-text "Other" answer, so an open-ended question carries only the options you would actually argue for and leaves the rest to "Other". Where the tool demands a second option, offer the strongest alternative you considered.
- Make each question stand on its own: the dialog can hide everything you wrote before it, so name the decision and the context it depends on in the question text itself.

**Splitting a round:** when the frontier holds more questions than one call allows, split the round across consecutive calls in frontier order, filling each call to the limit. The round ends when every call is answered; only then recompute the frontier. Never cap a round to fit the tool: a frontier question left out is a decision silently deferred.

## Asking a round inline

When no question tool is available (or the tool call fails), number each question and format the round like so:

```markdown
❓ **Q1** - **<question title>**: <question body, might be multiple paragraphs, including multiple choices>

➡️ <your recommended answer>

---

❓ **Q2** - **<question title>**: <question body, might be multiple paragraphs, including multiple choices>

➡️ <your recommended answer>
```

Word each question so "yes" accepts your recommended answer.
