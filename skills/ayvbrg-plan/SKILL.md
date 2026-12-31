---
name: ayvbrg-plan
description: "Plan: write a settled design as a spec and tickets in brain/plans/. Use when the user is happy with a design and wants it planned, or asks for a plan, spec or tickets."
---

# Ayvbrg plan

A plan is `brain/plans/<slug>/spec.md`. Work with several phases or PRs adds `tickets/<NN>-<slug>.md`. The slug is a few lowercase, hyphenated words in the user's terms, and it never changes. [Brain](../brain/SKILL.md) finds the project's `brain/` and owns its link and index rules.

When the workspace has `docs/agents/playbooks/ayvbrg-plan.md`, read it too. Its rules win.

The plan is the deliverable. Stop before any code.

1. **Size it.** When the change is one or two files with an obvious approach, say it needs no plan and stop.
2. **Search** `brain/plans` for each distinctive word of the request. Update a plan that has the same intent instead of adding one.
3. **Settle what is open.** Look up facts. Run a prototype for a question an experiment can answer. Ask the user only for product, money and preference calls, and run [grill-with-docs](../grill-with-docs/SKILL.md) when several are open.
4. **Write `spec.md`** with [to-spec](references/to-spec.md).
5. **Cut the PRs** in the spec's `## PRs` table, in the order they land. One PR is one change with its own proof. PRs that don't depend on each other branch from trunk. Give each a live check: a real run with a stated scenario and pass condition, because tests alone leave a PR unverified. When speed or cost matters, add the metric, the trunk baseline measured first, and the number that fails.
6. **Write the tickets** with [to-tickets](references/to-tickets.md) when there are several phases or PRs. A PR with one phase has one ticket, and a PR's last ticket carries its live check.
7. **Rebuild the index** until the script prints nothing, and commit the plan, both as Brain's Save section says.

Both references stop to check with the user: the test seams before you write the spec, and the ticket breakdown before you write the tickets. Wait for each answer. In a run the user left unattended, choose, and list both choices in the reply.

**Reply:** the plan's path, the PRs with what each waits for, and what stays unproven.
