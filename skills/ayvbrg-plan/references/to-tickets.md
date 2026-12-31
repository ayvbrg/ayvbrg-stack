# To tickets

Split a spec into **tracer bullet** tickets: vertical slices, each naming the tickets that block it.

1. Look for a change that makes the rest easier, and make it the first ticket.
2. Cut the PRs. One PR is one change with its own proof. PRs that don't depend on each other branch from trunk. Fill the spec's `## PRs` table in the order they land.
3. Cut each PR into tickets by the slice rules. A PR with one phase has one ticket.
4. Write each ticket from the template, numbered from `01` with blockers first. List it under the spec's `## Tickets`.

## Slice rules

- A slice cuts a narrow but complete path through every layer: schema, API, UI, tests.
- A finished slice can be shown or checked on its own.
- A slice fits in one fresh context window.
- A slice's acceptance boxes include each `verify-*` and `formal-verify-*` check its code reaches.
- A PR's last ticket carries the PR's live check: a real run with a stated scenario and pass condition. Tests alone leave a PR unverified. When speed or cost matters, add a box with the metric, the trunk baseline measured first, and the number that fails.

**Wide refactors are the exception to vertical slicing.** A **wide refactor** is one mechanical change (rename a column, retype a shared symbol) whose **blast radius** fans across the whole codebase, so a single edit breaks thousands of call sites at once and no vertical slice can land green. Don't force it into a tracer bullet; sequence it as **expand-contract**. First expand: add the new form beside the old so nothing breaks. Then migrate the call sites over in batches sized by blast radius (per package, per directory), each batch its own ticket blocked by the expand, keeping CI green batch to batch because the old form still exists. Finally contract: delete the old form once no caller remains, in a ticket blocked by every migrate batch. When even the batches can't stay green alone, keep the sequence but let them share an integration branch that all block a final integrate-and-verify ticket; green is promised only there.

## Template

```markdown
---
type: Ticket
description: Load when building or checking <this slice>.
state: ready
spec: "[[plans/<slug>/spec]]"
blocked-by: []
pr:
---

# <Title>

The end-to-end behavior this ticket makes work, from the user's side.

- [ ] <acceptance criterion>
- [ ] <the check that proves it, and what passing looks like>
```

`state` is `ready`, `in-progress`, `blocked` or `done`. `blocked-by` lists links, such as `"[[plans/<slug>/tickets/01-copy-tables]]"`. `pr` holds the URL once the PR exists. The **frontier** is every ticket whose blockers are all done. A rerun keeps existing numbers, states and checked boxes. The spec holds the goal and decisions, so a ticket links to it instead of repeating them.
