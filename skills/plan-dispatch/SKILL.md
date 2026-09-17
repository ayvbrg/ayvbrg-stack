---
name: plan-dispatch
description: "Use when the user asks to dispatch an approved plan in a new worker session, or a worker is assigned to execute its approved ticket graph."
disable-model-invocation: true
---

# Dispatch a plan

For a requested new local plan worker, follow [Launch a worker](references/launch.md) and stop after reporting the launch outcome. In an assigned worker session, follow Execution below. An explicit execute-here request also uses Execution; an ordinary execution request needs a new-session choice before launch. Workers never launch another plan worker; they may delegate bounded implementation and review work.

## Execution

Read the project tracker. For local plans, read the assignment, [plan-spec](../plan-spec/SKILL.md), and its session-ownership reference. Use the launch brief's absolute workspace root, not a tracker copy in your code worktree. Require the matching assignment, approved spec and tickets, satisfied plan dependencies, and recorded `implement` grant. Read that workspace's `docs/agents/playbook-plan-dispatch.md` extension when present.

For execute-here, reserve the plan through launch step 4 and record this session as its worker with launch state `running` and its observed host and session ID. External trackers retain their configured records and grants, with Execution in the current session; skip local plan-spec storage and assignment steps. Never create a local tracker to execute an external graph.

Separate local workers report through their coordinator's inbox. Execute-here reports through progress and the session reply. External trackers use their configured progress records and the session reply.

1. **Read the graph.** Resolve each ticket's repository, blockers, acceptance criteria, and verification commands. Recheck approved decisions. Report contradictions and decision gaps through that reporting route; continue independent, sufficiently specified tickets.
2. **Assign work.** Use [Delegate](../delegate/SKILL.md) and the [Implementer role](../ayvbrg-mode/references/delegates.md). Give each leaf exclusive files and a repository worktree containing its prerequisites. Independent tickets may run concurrently. Include exact checks, authorized operations, project context, and a leaf-owned internal directory.
3. **Implement and integrate.** Accept results through Delegate, then integrate and rerun affected checks. The worker owns Git integration; implementer leaves own application-code edits, including conflict and review fixes. Without a commit grant, retain local changes and review a frozen snapshot with file hashes. A finished leaf alone does not complete a ticket.
4. **Advance the graph.** Update the configured progress records with assignments, candidate identities, checks, blockers, and next actions. Start newly unblocked tickets. Follow Delegate's fallback and finished-agent cleanup rules. Keep failed assignments blocked, never done. Report material progress.
5. **Clean the candidate.** Run [No comments](../no-comments/SKILL.md) on the integrated changes, or reuse a valid pass. Give its writer exclusive files. Use the Simplification brief below when complexity warrants a separate review. Dispatch accepted fixes to an Implementer. Repeat affected checks and freeze the candidate, including uncommitted files when commits are withheld.
6. **Review and fix.** Use [Interrogate](../interrogate/SKILL.md#route) with `mode=adversarial`. Prepare one brief and dispatch both [Reviewers](../ayvbrg-mode/references/delegates.md#reviewers) against the same frozen candidate. Neither may have implemented it. Preserve two completed assessments through Delegate's review fallback. Triage and deduplicate findings; dispatch a fresh Implementer for confirmed fixes. Repeat cleanup, verification, and review affected by those changes.
7. **Deliver and report.** Follow [Opening a PR](../ayvbrg-mode/playbooks/opening-a-pr.md) within the recorded grants. Report ticket outcomes, checks, candidate identities, reviewer identities and substitutions, delivery links, and blockers through the selected route, then end execution. For execute-here, record the assignment's launch ID and end time in `progress.md` and set its launch state to `ended` in `plan.md` before replying. For local plans, the coordinator uses `plan-sync` to verify lifecycle closure. External trackers retain their own completion rules.

The worker finishes when the assigned acceptance criteria hold, both reviews cover the final candidate, and authorized delivery is verified. Otherwise return an evidenced blocker and preserved resume point. Ending execution does not move the plan to `done/`, grant a merge, or start monitoring.

## Leaf briefs

Read only the brief for the role being dispatched. Fill every placeholder with observed values or `none`:

| Assignment | Brief |
| --- | --- |
| Implement a ticket | [Implementation](references/implement.md) |
| Fix confirmed defects or integration failures | [Fix](references/fix.md) |
| Review a candidate | [Review](references/review.md) |
| Assess unnecessary complexity | [Simplification](references/simplify.md) |

[Task rules](references/RULES.md) own leaf boundaries. Provide accessible tracker records and relevant docs, not private parent notes. Resolve `{{RULES}}` and `{{SCRATCH}}` to absolute paths. Repository checks use the assigned worktree; shared plan updates use the canonical workspace root.
