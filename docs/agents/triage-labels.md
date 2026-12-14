# Triage Labels

The skills speak in terms of five canonical triage roles. This file maps those roles to the actual label strings used in this repo's issue tracker.

| Label in mattpocock/skills | Label in our tracker | Meaning                                  |
| -------------------------- | -------------------- | ---------------------------------------- |
| `needs-triage`             | `needs-triage`       | Maintainer needs to evaluate this issue  |
| `needs-info`               | `needs-info`         | Waiting on reporter for more information |
| `ready-for-agent`          | `ready-for-agent`    | Fully specified, ready for an AFK agent  |
| `ready-for-human`          | `ready-for-human`    | Requires human implementation            |
| `wontfix`                  | `wontfix`            | Will not be actioned                     |

When a skill mentions a role (e.g. "apply the AFK-ready triage label"), use the corresponding label string from this table.

Edit the "Label in our tracker" column to match whatever vocabulary you actually use.

## Evidence before `ready-for-agent`

Check a skill ticket's claim by its kind:

- **What the text says**, such as a broken convention or an outdated statement: reading the skill is enough.
- **What an agent or command will do**: it needs an observed session or a test. If the ticket has neither, try the scenario in a scratch repo during triage.

If, after that, nothing has shown the behavior and the fix would add text to a skill, apply `needs-info` and say what would settle it; if the fix adds no text, it can go ahead.
