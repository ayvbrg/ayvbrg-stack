---
name: plan-init
description: Initialize or repair the local .plans tracker and its indexes without an interactive setup prerequisite.
---

# Initialize plans

1. Read [Plan spec](../plan-spec/SKILL.md) and resolve the workspace root. Reuse a tracker the workspace instructions name, otherwise use `.plans/` at that root.
2. Run [Initialize local planning](../setup-ayvbrg-skills/local-planning.md). Keep existing records and workspace-specific configuration.
3. List every `plan.md` and link each one missing from `.plans/README.md`. Leave an ambiguous legacy record where it is and report it.
4. Return the tracker root, the files created or repaired, and any legacy migration still needed.

Initializing needs no plan, worker, commit, or interview.
