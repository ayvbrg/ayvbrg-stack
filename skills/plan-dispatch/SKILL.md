---
name: plan-dispatch
description: "Use when the user asks to execute a ready plan here or in a new worker session, or a worker is assigned its ticket graph."
disable-model-invocation: true
---

# Dispatch a plan

For a requested new local plan worker, follow [Launch a worker](references/launch.md). In an assigned worker session, follow Execution below. Run ordinary execution requests in the current session unless the user's current request or standing instructions select a separate session. Workers never launch another plan worker; they may delegate bounded implementation and review work. Interpret recorded operations through [Never block on the human](../principles/references/never-block-on-the-human.md).

## Execution

Read the project tracker. For local plans, read the assignment, [plan-spec](../plan-spec/SKILL.md), and its session-ownership reference. Use the launch brief's absolute workspace root, not a tracker copy in your code worktree. Run [Prepare the requested graph](#prepare-the-requested-graph) to validate lifecycle and readiness, promote any draft, and supply missing records before reservation. Then require the matching assignment, ready spec and tickets, and satisfied plan dependencies. Derive the `implement` operation from the execution request if metadata is empty, and record its actual source and limits. Read that workspace's `docs/agents/playbook-plan-dispatch.md` extension when present.

For execute-here, inspect the assignment and live worker before reservation. Resume a matching current-session assignment without reacquiring its claim or moving the folder again. An active or unknown different worker retains ownership; use the session-ownership recovery procedure before any transfer. For a recovered `open` plan, use the session-ownership recovery procedure to create a replacement assignment without moving the folder. For an unassigned ready plan in `next`, reserve through launch step 4 and record this session as its worker with launch state `running` and its observed host and session ID. Record the current model and effort when observable, otherwise `unknown`; do not substitute the separate-worker role settings. External trackers retain their configured records and operation scope, with Execution in the current session; skip local plan-spec storage and assignment steps. Never create a local tracker to execute an external graph.

After accepting the graph, record `execution: plan-dispatch` in the local plan or the external tracker's execution record.

Separate local workers report through their coordinator's inbox. Execute-here reports through progress and the session reply. External trackers use their configured progress records and the session reply.

1. **Read the graph.** Read the spec's selected task playbook and project extension when recorded. Reuse valid completed-step evidence and enforce every outstanding investigation, design, implementation, and verification requirement alongside this execution loop. Keep coordination in this worker; do not rerun mode routing or send a whole orchestration playbook to an implementation leaf. Resolve each ticket's repository, blockers, acceptance criteria, and verification commands. Recheck settled decisions. Report contradictions and decision gaps through that reporting route; continue independent, sufficiently specified tickets.
2. **Assign work.** Use [Delegate](../delegate/SKILL.md) and the implementation role required by the selected task playbook, falling back to the [Plan implementer role](../ayvbrg-mode/references/delegates.md#implementation) when none is specified. Give each leaf exclusive files and a repository worktree containing its prerequisites. Independent tickets may run concurrently. Include exact checks, task-derived operation scope, project context, and a leaf-owned internal directory.
3. **Implement and integrate.** Accept results through Delegate, then integrate and rerun affected checks. The worker owns Git integration; implementer leaves own application-code edits, including conflict and review fixes. When the task does not include commits, retain local changes and review a frozen snapshot with file hashes. A finished leaf alone does not complete a ticket.
4. **Advance the graph.** Update the configured progress records with assignments, candidate identities, checks, blockers, and next actions. Start newly unblocked tickets. Follow Delegate's fallback and finished-agent cleanup rules. Keep failed assignments blocked, never done. Report material progress.
5. **Clean the candidate.** Run [No comments](../no-comments/SKILL.md) on the integrated changes, or reuse a valid pass. Give its writer exclusive files. Use the Simplification brief below with the Plan simplification reviewer role when complexity warrants a separate review. Dispatch accepted fixes to a Plan fixer. Repeat affected checks and freeze the candidate, including uncommitted files when commits are withheld.
6. **Review and fix.** Use [Interrogate](../interrogate/SKILL.md#route) with `mode=adversarial`, passing both [Plan reviewers](../ayvbrg-mode/references/delegates.md#plan-reviewers) as its review panel. Prepare one brief for the same frozen candidate. Neither reviewer may have implemented it. Preserve two completed assessments through Delegate's review fallback. Triage and deduplicate findings; dispatch a fresh Plan fixer for confirmed fixes. Repeat cleanup, verification, and review affected by those changes.
7. **Deliver and report.** Follow [Opening a PR](../ayvbrg-mode/playbooks/opening-a-pr.md) within the recorded operation scope. Report ticket outcomes, checks, candidate identities, reviewer identities and substitutions, delivery links, and blockers through the selected route, then end execution. For execute-here, record the assignment's launch ID and end time in `progress.md` and set its launch state to `ended` in `plan.md` before replying. For local plans, the coordinator uses `plan-sync` to verify lifecycle closure. External trackers retain their own completion rules.

The worker finishes when the assigned acceptance criteria hold, both reviews cover the final candidate, and requested delivery is verified. Otherwise return an evidenced blocker and preserved resume point. Ending execution does not move the plan to `done/` or add merge or monitoring work beyond the requested outcome.

## Prepare the requested graph

Run this preparation only when the request selects graph execution or a separate plan worker. Reuse the selected record, settled design, and existing tickets. Record unresolved product intent as a blocker rather than inventing decisions.

For local plans, capture a missing record through [Plan-add](../plan-add/SKILL.md). A completed record gets a linked successor instead of being reopened. For a draft, use [Plan-write](../plan-write/SKILL.md) to validate the settled spec and promote its folder to `next`, including when spec content already exists. Preserve valid content and evidence during that promotion. For an existing `open` direct record, use [To-spec](../to-spec/SKILL.md) to write the spec in place; preserve lifecycle, assignment, progress, and existing evidence. A `next` record missing spec content is repaired in place through To-spec as well. External trackers use To-spec on their existing parent record.

Use [To-tickets](../to-tickets/SKILL.md) only for a missing or invalidated graph. Require a ready spec, valid tickets, satisfied dependencies, and request-derived operation scope before execution or launch. Preparation does not terminate another worker, replace a claim, or start implementation. The owning coordinator updates shared plan content under the session-ownership contract.

## Leaf briefs

Read only the brief for the role being dispatched. Fill every placeholder with observed values or `none`:

| Assignment | Brief |
| --- | --- |
| Implement a ticket | [Implementation](references/implement.md) |
| Fix confirmed defects or integration failures | [Fix](references/fix.md) |
| Review a candidate | [Review](references/review.md) |
| Assess unnecessary complexity | [Simplification](references/simplify.md) |

[Task rules](references/RULES.md) own leaf boundaries. Provide accessible tracker records and relevant docs, not private parent notes. Resolve `{{RULES}}` and `{{SCRATCH}}` to absolute paths. Repository checks use the assigned worktree; shared plan updates use the canonical workspace root.
