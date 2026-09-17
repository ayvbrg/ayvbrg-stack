---
provider: plans
project: <project-slug>
root: docs/plans
---

# Issue tracker

Plans live in `docs/plans/<state>/<id>/` at this tracker's workspace root. Read global `plan-spec` for layout, lifecycle, and session ownership. Set `PLAN` to the selected plan directory.

## Workflow contract

- **Fetch.** Find the plan by ID across lifecycle folders. Read `plan.md` and its linked records.
- **Spec.** Write `plan.md` with `to-spec`'s template. Preserve metadata and capture evidence in Further Notes. `plan-write` owns promotion to `next/`.
- **Tickets.** Publish the approved `to-tickets` breakdown as one file per ticket in `$PLAN/tickets/<NN>-<slug>.md`, numbered from `01` in dependency order, blockers first. Use the template below and link blocking tickets. On reruns, reuse IDs and preserve status and evidence.
- **Parent.** Add ticket links and breakdown approval to the spec's Further Notes. Preserve the rest of the spec and its lifecycle.
- **Status.** Tickets use `ready-for-agent`, `running`, `blocked`, or `done`. Work the frontier whose blockers are all done. Writing specs or tickets does not start execution.

```markdown
# <NN>: <Ticket title>

**Parent:** [<Plan title>](../plan.md)

**What to build:** The end-to-end behaviour from the user's perspective.

**Blocked by:** Linked ticket numbers and titles, or "None (can start immediately)".

**Status:** ready-for-agent

- [ ] Acceptance criterion 1
- [ ] Acceptance criterion 2
```

Avoid implementation file paths or code snippets in tickets, except decision-rich prototype snippets allowed by `to-tickets`.

## Wayfinding operations

The coordinator owns the shared map and new decision records. Other decision sessions edit only their assigned record and send resolutions, new questions, and proposed map changes to the coordinator's inbox. The coordinator applies those map updates after checking the evidence.

- **Map.** Reuse the selected draft, or create one with `plan-add`. Save Wayfinder's map body in `$PLAN/map/map.md` and link it from `plan.md`.
- **Child.** Save Wayfinder's Question body in `map/decisions/d01-<question>.md` with Kind, Depends on, and Decision state.
- **Frontier.** Select the first `open`, unclaimed decision in filename order whose prerequisites are `resolved`. Missing or duplicate IDs, cycles, and `excluded` prerequisites block it. Decision IDs are local to the map.
- **Claim.** The coordinator assigns the decision, records owner and claim time, and sets `claimed`.
- **Resolve.** Record Answer and Sources; set `resolved`, or `excluded` for an exclusion. The coordinator links resolved answers from Decisions so far and exclusions from Out of scope. The plan stays in drafts.
