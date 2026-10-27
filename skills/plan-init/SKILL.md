---
name: plan-init
description: Initialize or repair the local .plans tracker and its indexes without an interactive setup prerequisite.
---

# Initialize plans

Read [Plan spec](../plan-spec/SKILL.md) and resolve the workspace root. Reuse an explicitly configured tracker. When no local tracker exists, use `.plans/` at that root.

Run [Initialize local planning](../setup-ayvbrg-skills/local-planning.md) directly. Preserve existing records and workspace-specific configuration. Domain-document and worktree preferences are independent of tracker initialization.

Check `.plans/README.md`, `.plans/inbox/workspace.md`, and `docs/agents/issue-tracker.md`. Enumerate existing `plan.md` files and verify each is indexed. Repair missing links without moving ambiguous legacy records.

Return the tracker root, files created or repaired, and any legacy migration still needed. No plan, worker, commit, or setup interview is required merely to initialize the tracker.
