# Maintain the plan lifecycle

Ayvbrg mode coordinates durable records for every requested project change, including focused fixes, documentation edits, and autonomous runs. Apply this procedure alongside the selected task playbook. The task playbook owns investigation, design, implementation roles, cleanup, verification, and delivery. Tracking does not replace or skip any of those steps.

## Resolve and capture

Resolve the project's tracker from its instruction map and existing records. If setup is absent, use [Init-ayvbrg-skills](../../init-ayvbrg-skills/SKILL.md) within the requested scope. Preserve an established external tracker instead of creating a second local queue. Resolve shared workspace ownership before writing from a worktree.

Search existing records and reuse the plan for this outcome. For local plans, read [Plan-spec](../../plan-spec/SKILL.md) and capture a missing draft through [Plan-add](../../plan-add/SKILL.md) before implementation. For external trackers, create or reuse their native draft or parent record under the tracker contract. For GitHub Issues, the same parent issue holds the captured request and later spec; pass its URL to To-spec for an update rather than creating another issue. Record assignment, progress, delivery gates, and final Resolution as dated comments on that parent, with ticket links in its body. After evidence satisfies the gates, the coordinator closes completed child tickets and the parent. To-tickets only creates and links tickets; it does not perform closure. For other providers, resolve equivalent record, update, progress, and close operations from the configured tracker and observed tool interface before writing. Missing operations are a setup gap to repair, not a reason to create a second tracker. Record the request, source, scope, selected playbook and project extension, known evidence, open decisions, and next action. An unfinished outcome retains its ID across turns and handoffs.

Read-only questions and status checks do not create or mutate records. Capture-only requests stop at the draft. Explicit local-only or no-tracker-write limits take precedence; preserve an allowed local handoff when requested and report the tracking limitation. Missing tracker access does not justify inventing a successful save. Continue independent work allowed by the request and retain a resume point in the session when no durable destination is writable.

## Settle and specify

Run the selected playbook's investigation and design steps. Save conclusions and evidence in the owning record as they become available. Use prototypes for observable uncertainties and settle routine engineering choices without confirmation rounds. Use [Wayfinder](../../wayfinder/SKILL.md) when the user asks for its interactive decision map. Do not force an interview into an autonomous run. Record genuinely unresolved product intent as a blocker and continue independent work.

For focused work, keep a concise record of the outcome, scope, decisions, acceptance criteria, verification, and next action. A full spec and ticket breakdown are optional. Before implementation, activate that record through [Direct execution](../../plan-spec/SKILL.md#direct-execution), then continue the selected task playbook.

Use [Plan-write](../../plan-write/SKILL.md) and [To-tickets](../../to-tickets/SKILL.md) when the user requests a spec and graph or the selected planning workflow needs them for phased work. External trackers use [To-spec](../../to-spec/SKILL.md). Reuse matching records. Specs and tickets link the selected playbook, required roles, acceptance criteria, and verification evidence. A diagnostic experiment or throwaway prototype may precede the settled spec under its task playbook; record its purpose and outcome.

A planning-only request stops with the requested records. An implementation request continues automatically. Merely creating a record, spec, or tickets does not change the execution route.

## Execute and record

Keep the matching task playbook in charge of execution. Feature, Bug fix, Refactoring, and other focused playbooks retain their own delegation, review, verification, and delivery steps. Figure it out retains its experiment loop, judges, and decision trail for large or cross-cutting work. Durable records support these workflows without adding Plan-dispatch's review panel.

Use [Plan-dispatch](../../plan-dispatch/SKILL.md) when the user asks to execute a named ticket graph, explicitly dispatches a plan, or requests a separate plan worker. A request to plan and then execute the resulting ticket graph also selects it. An incidental graph, a saved progress record, ticket count, or resuming a conversation does not. Resume the recorded execution route unless the request changes it.

When Plan-dispatch is selected, pass the task playbook, completed-step evidence, outstanding requirements, and role settings. It owns graph scheduling, integration, both independent final-candidate reviews, and delivery. Preserve the selected task playbook's additional requirements inside that loop rather than running competing execution loops. If the source workflow is Figure it out, carry its hypotheses, measurements, judges, decision trail, and whole-outcome check into the graph execution.

To switch an active direct record to graph execution, the owning coordinator writes or updates the spec through To-spec and creates tickets in the existing record. Preserve its `open` state, assignment, and evidence; do not use Plan-write to move an active folder backwards. Plan-dispatch validates readiness and reuses the matching current-session assignment, or follows [Launch a worker step 2](../../plan-dispatch/references/launch.md) to end the current-session assignment and reserve a separate-worker assignment while keeping the same coordinator. Record the new execution route once it accepts the graph.

Update ticket and progress records after each meaningful result and before a handoff, pause, or final reply. Include decisions and their basis, blockers, worker identities, candidate revisions, exact checks and outcomes, delivery links, and the next action. Link existing evidence instead of copying it into competing logs. Invalidate affected readiness and checks when decisions change. A failed check or incomplete worker stays unfinished.

## Reconcile and close

After the task playbook completes requested delivery, record that execution ended. For a local current-session assignment, the selected execution workflow records the launch ID and end time in progress and sets its assignment state to `ended`. The same session resumes its coordinator role and runs [Plan-sync](../../plan-sync/SKILL.md) before the final reply. For a separate worker, the coordinator verifies that execution ended, records the assignment as `ended`, and runs Plan-sync. External trackers retain their native closure rules with equivalent acceptance and delivery evidence.

Close only when the recorded delivery gates hold. A PR may satisfy a PR-delivery request; it cannot satisfy a required merge or rollout. Otherwise preserve the open record with the missing evidence and next action. Closure does not add monitoring, merging, deployment, or notifications to the requested outcome.

Return the plan or tracker reference, verified result, delivery links, and any remaining blocker. A correction to unfinished work updates its existing record and invalidates affected evidence. After a local plan has closed, capture a linked successor through Plan-add instead of moving the completed folder backwards. Preserve the prior Resolution and link both outcomes. External trackers use their supported follow-up or reopening operation with the previous evidence retained.

## Manual progression

Direct skills remain available for deliberate stage-by-stage work: Plan-add captures an idea, Wayfinder resolves requested decision work, Plan-write or To-spec writes the settled spec, To-tickets creates the graph, and Plan-dispatch implements it. Each direct request keeps its own stopping point. When a stage returns to an encompassing Ayvbrg-mode implementation request, the mode continues to the next required stage.
