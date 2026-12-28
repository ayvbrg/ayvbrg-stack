# Local issue tracker

This workspace tracks work in `.plans/`. The installed `plan-spec` skill owns the layout, lifecycle, slug, move, and main-thread rules. GitHub issues are source links, and PRs deliver code. Pass workers the absolute workspace root and tracker path, including from product worktrees.

## Record filenames

Session-owned records (notes, progress, briefs, and decision trails) are named `<timestamp>-<session-id>-<slug>.<ext>`. The timestamp is UTC from `date -u +%Y%m%dT%H%M%SZ`. The session ID is the host's own, or one local UUID per session, with unsafe characters turned into hyphens. The slug is a lowercase hyphenated subject. Resume the same file for the same session and subject, and give a distinct record or a revised brief a new timestamp. Plan IDs, `plan.md`, `spec.md`, and ticket IDs stay stable.

## Claim lock

Folders hold the state, so the tracker keeps no index. Claim a plan through the lock script, with the workspace root, the session ID, and a short command that rereads `Main session` before setting it. Other edits need no lock. Keep work, model calls, and waits outside it.

```bash
~/.agents/skills/plan-spec/scripts/plan-index-lock "$root" "$session" \
	uv run --no-project python - <<'PY'
# reread Main session, then write the claim here
PY
```

Call the script instead of inlining a lock, because an inline `rm -f` makes Codex ask for approval. On contention it exits 75 and prints the holder from `.plans/.index-write-lock/owner`. Retry the claim later. Remove a lock only after confirming that its recorded process and session stopped, because age alone proves nothing.

## Working records

Workers follow `~/.agents/skills/ayvbrg-mode/references/progress-tracking.md`. Records live with their plan. Authorized work with no plan gets a minimal `plan.md` in `drafts`, or in `open` when it is already underway.

| Record | Path and writer |
| --- | --- |
| Decisions, assignments, position, delivery | `plan.md`, the main thread |
| Checklist, checks run, evidence links | `progress/<name>.md`, that session |
| Assignment | `briefs/<name>.md`, the sender before dispatch, then unchanged |
| Notes | `notes/<name>.md`, that session |
| Decision trail, when required | `decisions/<name>.tsv`, that session |

Link a record from `plan.md` when a fresh session needs it. `rg --files --hidden` finds the rest. Workers return results, and the main thread accepts them into `plan.md`. A changed assignment gets a new brief linked to the old one. Put the plan ID beside every plan link in briefs and inbox lines, so the link still resolves after a move. Immutable records keep their old paths. Link evidence instead of copying it.

## Status vocabulary

Specs and tickets carry a `Status:` line. `ready-for-agent` is the triage label from the spec and ticket templates, written as a line, not a GitHub label. Tickets then move through `blocked`, `in-progress`, and `done`. These lines are separate from the plan folder's state.

## Spec and tickets

The [Multi-phase plan](~/.agents/skills/ayvbrg-mode/playbooks/multi-phase-plan.md) playbook writes both. Its [to-spec](~/.agents/skills/ayvbrg-mode/references/to-spec.md) reference gives the plan's `spec.md`, not an issue, with `Status: ready-for-agent` near the top and plan-spec's additions after the template. Its [to-tickets](~/.agents/skills/ayvbrg-mode/references/to-tickets.md) reference gives `tickets/<NN>-<slug>.md` in dependency order inside the same plan folder, in place of the `.scratch/` example. Each uses the local ticket template with a `**Spec:** ../spec.md` line under its title. The frontier is the tickets whose blockers are done. A rerun keeps existing IDs, statuses, and evidence.

## Plan execution

`$ayvbrg-mode dispatch plan <slug-id>`, or `implement <slug-id>`, reads `plan.md`, claims the plan, and moves a draft to `open`. Then it picks the playbook by the number of PRs:

- **One PR.** Full-stop, or Full-send under a merge grant, takes the tickets as its task graph. A plan with no tickets runs as one ticket with `plan.md` as its brief.
- **Several PRs.** Autopilot-stack, or Autopilot-full under a merge grant, takes the PR sections as its queue. Each owner gets one section and its tickets as the brief, and checks the boxes with evidence. A PR starts once the PRs it waits for have met their gates, or stacks on an open one under Autopilot-stack. When every remaining PR waits on a merge or rollout, record the wait in Current position, leave the plan `open`, and hand off.

Before spawning implementers, record the branches, base, acceptance, and checks in Delivery. Then record each ticket's head as it merges, and finally the PR, verified head, and verdict. The plan stays `open` until [plan-sync](~/.agents/skills/plan-sync/SKILL.md) confirms the gate.

## Inbox

A note for another plan's main thread is one checkbox line in that plan's `inbox.md`, under plan-spec's Inbox rule. A plan's Current position is its handoff. The tracker has no shared inbox or handoff folder.

## Scratch

Throwaway output goes in `artifacts/<task>/`, which Git ignores: analysis, review rounds and their repros, probes, prototypes, decision logs, and any other file nobody will cite later. Proof a plan needs goes in that plan's `evidence/` folder instead. Never create a scratch folder anywhere else in the workspace, including inside a task's worktree folder.
