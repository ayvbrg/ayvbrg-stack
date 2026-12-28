### Multi-phase or multi-PR plan

**You own the plan, not the code. The plan is a checklist an owner runs box by box and the operator audits from the evidence.** The plan is the deliverable. Do not implement.

1. When the change is one or two files with an obvious approach, skip the plan. Say so and stop.
2. Read [plan-spec](../../plan-spec/SKILL.md) and the workspace tracker, then claim the named plan and read its Journal for the decisions grilling settled. When no plan exists, create it with [plan-add](../../plan-add/SKILL.md).
3. Settle open questions by prototype before you write, per `playbooks/prototype.md`. Ask the operator only about a product or preference call that no run can settle.
4. Write `spec.md` in the plan folder from [to-spec](../references/to-spec.md). Use that reference and to-tickets for their format and rules. Skip their steps that publish to a tracker or check with the user, because step 8 hands the whole plan to the operator.
5. Write the plan under `## PRs` in `plan.md`. Open with what changes, what is out of scope, the PR ids (`PR-1`, `PR-2`) in landing order, and the dependency graph, which says which PRs are independent and branch from trunk, which wait for which, and the files each may touch. Cut the PRs by the slicing and wide-refactor rules in [to-tickets](../references/to-tickets.md). Then one section per PR. One PR is one change with its own evidence (the **sequence-verifiable-units** principle skill). Each section has checkboxes for what it depends on, the files it edits, the one change it builds, the result you see, and its verification.
6. Tests alone are not sufficient verification. A PR is verified only when its unit, live, and perf boxes are all checked. Each live box drives the real surface with a concrete scenario and a pass predicate. The perf box names the metric, the probe, the trunk baseline measured first, and the number that fails. A PR that changes an interaction waits for the operator's review before merge. Take the live boxes from the project's `verify-*` skills. When it has none, write the exact command or user path to run. Add a box for each `formal-verify-*` skill whose covered code the PR touches. Name any new risk to money, data, or ordering that no formal check covers.
7. Write every PR's phases as `tickets/<NN>-<slug>.md` in the plan folder, from the local template in [to-tickets](../references/to-tickets.md). A PR with one phase has one ticket. Link the tickets from their PR's section.
8. Say in Current position that the plan is ready to dispatch. Hand back the plan path and stop. Execution starts on the operator's explicit go, with `dispatch plan <plan-id>`.

**Reply:** the plan path, the PR ids with their dependencies and the review-gated set, and what stays unproven.
