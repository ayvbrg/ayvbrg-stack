# Multi-phase or multi-PR plan

Prepare an approved spec and ticket graph in the configured tracker for work that spans phases or PRs. Those records are the plan. Implementation starts when the user asks to execute them.

1. For a small change with an obvious approach, explain that a multi-phase plan is unnecessary and stop.
2. Resolve technical unknowns that affect the plan. Use [Prototype](prototype.md) for questions that need an experiment, and the Cheap explorer role in [Delegates](../references/delegates.md) for exploration slices. Preserve relevant findings for the spec or affected ticket. Ask the user about product or preference decisions that evidence cannot settle, following [Never block on the human](../../principle-never-block-on-the-human/SKILL.md).
3. Reuse an approved spec when it covers the requested work. For a local plans tracker, capture a missing draft with [plan-add](../../plan-add/SKILL.md). Run [plan-write](../../plan-write/SKILL.md) only when the human asks to write the settled draft; otherwise return the draft and stop. Other trackers use [to-spec](../../to-spec/SKILL.md). The tracker spec owns scope, design decisions, rejected alternatives, shared risks, and links to prototype evidence. Record only context that affects the work.
4. Reuse approved tickets when they cover the spec; otherwise run [to-tickets](../../to-tickets/SKILL.md) with the spec reference. Each tracker ticket owns its repository, blockers, acceptance criteria, relevant risks, verification requirements, and links to the context its executor needs. Preserve approved scope and blockers. Tickets may share a PR according to the execution playbook's grouping.
5. Apply [writing-for-agents](../../writing-for-agents/SKILL.md) and [unslop](../../unslop/SKILL.md) to the records. Confirm every ticket is reachable from the spec or parent tracker item, blocker references resolve, and the graph covers the approved scope. Return the tracker references and any unresolved decisions, then stop. The user can point [Plan-dispatch](../../plan-dispatch/SKILL.md) directly at those records.

## Verification requirements

Put requirements on the affected tickets so the executor can read them without loading this planning playbook. Choose checks from the changed behavior, uncertainty, and repository requirements. Each check names the command or interaction, pass predicate, and evidence to retain. A missing check is a gap to report, not a pass.

Exercise behavior changes on the real CLI, UI, or other affected system. Run CLI commands directly and check their results. Reuse a relevant repository verification skill when available. For browser work, follow [Browser tools](../references/browser-tools.md); native mobile uses the repository's simulator tooling. Use [create-verification-skill](../../create-verification-skill/SKILL.md) only when a reusable procedure would help future work or the user requests it. Record missing tooling and what would unblock the affected check on the ticket.

Add regression tests and performance probes where they address a relevant failure risk. Use independent verification where it adds judgment or the execution playbook requires it, with no fixed agent count. Screenshots or video belong where they demonstrate the result or the user requests them. Link supporting artifacts from the tracker record that needs them.

Require verification receipts to identify the head, base, commands, inputs, and relevant environment. After a head or base change, the executor inspects its effect and reruns affected checks before a readiness verdict or merge. Receipts remain reusable only while their assumptions hold; an unchanged patch ID alone is insufficient.

## Handoff

The tracker records own task-specific requirements; the execution playbook owns reviewer responsibilities and the lifecycle. Follow [Opening a PR](opening-a-pr.md) for delivery and stack guidance, [Shipping](shipping.md) for requested merges, and [Bugbot triage](../references/bugbot-triage.md) for bot feedback. Link relevant shared guidance instead of copying it into each ticket.

Complete when the approved spec and ticket graph are saved in the configured tracker and can be reached from the returned references. Report any save or access failure as a blocker. No separate plan file or appendices are required.

**Reply:** spec or parent tracker reference, ticket references and blockers, unresolved decisions, and the execution playbook. Do not start implementation as part of planning.
