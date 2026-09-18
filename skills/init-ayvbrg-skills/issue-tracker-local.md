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
- **Tickets.** Publish the validated `to-tickets` breakdown as one file per ticket in `$PLAN/tickets/<NN>-<slug>.md`, numbered from `01` in dependency order, blockers first. Use the template below and link blocking tickets. On reruns, reuse IDs and preserve status and evidence.
- **Parent.** Add ticket links and the breakdown's request source to the spec's Further Notes. Preserve the rest of the spec and its lifecycle.
- **Status.** Triage state is recorded as a `Status:` line near the top of each issue file (see `triage-labels.md` for the role strings)
- Comments and conversation history append to the bottom of the file under a `## Comments` heading

## Wayfinding operations

Used by [wayfinder](../wayfinder/SKILL.md). The **map** is a file with one **child** file per ticket.

- **Map** (the Notes / Decisions-so-far / Fog body); Reuse the selected draft, or create one with `plan-add`. Save Wayfinder's map body in `$PLAN/map/map.md` and link it from `plan.md`.
- **Child Ticket** `$PLAN/map/issues/d01-<question>.md` numbered from `01`, with the question in the body. A `Type:` line records the ticket type (`research`/`prototype`/`grilling`/`task`); a `Status:` line records `claimed`/`resolved`.
- **Blocking**: a `Blocked by: NN, NN` line near the top. A ticket is unblocked when every file it lists is `resolved`.
- **Frontier**: scan `$PLAN/map/issues/` for files that are open, unblocked, and unclaimed; first by number wins.
- **Claim**: set `Status: claimed` and save before any work.
- **Resolve.** append the answer under an `## Answer` heading, set `Status: resolved`, then append a context pointer (gist + link) to the map's Decisions-so-far in `$PLAN/map/map.md`.
