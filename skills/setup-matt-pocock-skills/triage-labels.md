# Triage Labels

The skills speak in terms of five canonical triage roles. This file maps those roles to the actual label strings used in this repo's issue tracker.

| Label in mattpocock/skills | Label in our tracker | Meaning                                  |
| -------------------------- | -------------------- | ---------------------------------------- |
| `needs-triage`             | `needs-triage`       | Maintainer needs to evaluate this issue  |
| `needs-info`               | `needs-info`         | Waiting on reporter for more information |
| `ready-for-agent`          | `ready-for-agent`    | Fully specified, ready for an AFK agent  |
| `ready-for-human`          | `ready-for-human`    | Requires human implementation            |
| `wontfix`                  | `wontfix`            | Will not be actioned                     |
| `ready-to-implement`       | `ready-to-implement` | Queued for an implementation session     |
| `agent-working`            | `agent-working`      | An agent session holds this issue        |

When a skill mentions a role (e.g. "apply the AFK-ready triage label"), use the corresponding label string from this table.

The last two are the **queue** and the **lock** for human-driven issue pools. `ready-for-agent` judges an issue — it is specified well enough that an agent *could* work it. `ready-to-implement` decides the work: start it now. Only the second one pools, so a well-written issue is never implemented merely for being well written. `agent-working` marks that a session holds the issue; queue queries exclude it so two sessions never claim the same one. `/work-until-done` takes a named spec and its tickets rather than claiming from this queue.

Edit the right-hand column to match whatever vocabulary you actually use.
