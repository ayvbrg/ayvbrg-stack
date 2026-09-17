---
provider: plans
project: <project-slug>
root: .scratch
---

# Issue tracker

Plans live in `.scratch/<state>/<project-slug>-<area>-<outcome>/plan.md` at the project root owning this tracker. Read global `plan-spec` first for layout, lifecycle, grants, and after-write checks. Set `PLAN` to the selected plan directory.

## Workflow contract

- **Capture.** `plan-add` saves the request and a bounded context snapshot in `drafts/`. Search prior plans and relevant service messages. The human chooses Wayfinder or grilling; agents do not choose or resolve design decisions for them. Investigations with no change stay in drafts.
- **Fetch.** Find the immutable ID across lifecycle folders and read `plan.md`.
- **Spec.** `to-spec` uses its own template in `plan.md`, preserving metadata and capture evidence in Further Notes. `plan-write` calls it after decisions are settled, then moves the whole folder to `next/` when approval holds. A direct `to-spec` call writes only; it does not promote or dispatch.
- **Tickets.** After the human approves `to-tickets`' breakdown, run `mkdir -p "$PLAN/tickets"` and save one file per slice as `tickets/<NN>-<slug>.md`, blockers first. Use the template below. Record approval and ticket links in the spec's Further Notes. Link blockers and record verification commands, working directories, and pass conditions with acceptance criteria. On reruns, reuse stable IDs and preserve status and evidence; changed scope needs renewed approval.
- **State.** Plan folders own lifecycle. Ticket Status is `ready-for-agent`, `running`, `blocked`, or `done`; a ready ticket can still wait on blockers. Dispatch needs the approved graph. Spec and ticket writes stop before execution.

```markdown
# <NN>: <Ticket title>

**Parent:** [<Plan title>](../plan.md)
**What to build:** <end-to-end behaviour>
**Blocked by:** <linked ticket numbers and titles, or None>
**Status:** ready-for-agent

- [ ] <Acceptance criterion>
```

## Wayfinding operations

- **Map.** Reuse the selected draft; use `plan-add` when absent. Run `mkdir -p "$PLAN/map/decisions"`. Write `map/map.md` using Wayfinder's map body and link it from `plan.md`. Maps travel with their plan folder.
- **Child.** `map/decisions/d01-<question>.md` uses Wayfinder's Question body, with title, Kind, Depends on, and Decision state. States are `open`, `claimed`, `resolved`, or `excluded`.
- **Frontier.** List decision files in filename order. Select the first open, unclaimed question whose prerequisites are resolved. Missing or duplicate IDs, cycles, and excluded prerequisites block it. Decision IDs are local to the map; plan `blocked-by` uses plan IDs.
- **Claim and resolve.** The coordinator records owner and claim time; workers return findings. Record Answer and Sources in the decision, then link its gist from Decisions so far. Exclusions go in Out of scope. Follow Wayfinder's session limits and grilling's rounds; the human supplies design decisions. Resolved research is evidence, not approval. Keep the draft until `plan-write`; retain its map after delivery.
