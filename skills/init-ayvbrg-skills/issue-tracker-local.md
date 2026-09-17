---
provider: plans
project: <project-slug>
root: .scratch
---

# Issue tracker

Plans live under `.scratch/` at the project root owning this tracker. Use `<project-slug>-<area>-<outcome>.md`. Read global `plan-spec` first for the format, lifecycle, grants, and after-write checks.

## Workflow contract

- **Fetch.** Find the immutable plan ID across lifecycle folders and read the full file.
- **Spec.** `to-spec` writes settled decisions into the selected plan using plan-spec's format. Use `plan-add` when no plan is selected. Move a draft to `next` when the readiness gate holds and approval is recorded; otherwise report what is missing. Preserve decisions and execution history; material scope changes pause execution until renewed approval.
- **Tickets.** `to-tickets` saves approved slices under Execution steps in the same plan, replacing separate tickets. Each step has a stable ID, outcome, checks with commands and working directories, dependencies, state, owner, and evidence. States are pending, running, blocked, or done. Separate plans require approval of the split.
- **State.** Lifecycle folders replace triage labels. Spec and ticket writes stop before dispatch.

## Wayfinding operations

- **Map.** Use the selected draft with Wayfinder's map sections. Run `plan-add` first when none is selected.
- **Child.** A heading such as `### d01: Retry policy` holds Kind, Question, Depends on, and Decision state. States are open, claimed, resolved, or excluded.
- **Blocking.** Depend on decision IDs within the draft. Every prerequisite must be resolved; missing IDs and cycles block work. `blocked-by` remains reserved for dependencies between plans.
- **Frontier.** The first open, unclaimed, unblocked decision in document order.
- **Claim.** The coordinator records owner and claim time before work. Workers return findings to that writer.
- **Resolve.** Save Answer and Sources under the decision, mark it resolved, and link it from Decisions so far. Excluded decisions go in Out of scope. A resolved map is ready for `to-spec`, not implementation completion.
