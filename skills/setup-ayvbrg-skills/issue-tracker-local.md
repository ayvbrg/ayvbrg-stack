# Local issue tracker

This workspace tracks work in `.plans/`. The installed `plan-spec` skill owns the layout, lifecycle, slug, move, and main-thread rules. GitHub issues are source links, and PRs deliver code. Pass workers the absolute workspace root and tracker path, including from product worktrees.

## Record filenames

Session-owned records (notes, progress, briefs, decision trails, inbox messages, and handoffs) are named `<timestamp>-<session-id>-<slug>.<ext>`. The timestamp is UTC from `date -u +%Y%m%dT%H%M%SZ`. The session ID is the host's own, or one local UUID per session, with unsafe characters turned into hyphens. The slug is a lowercase hyphenated subject. Resume the same file for the same session and subject, and give a distinct record or a revised brief a new timestamp. Plan IDs, `plan.md`, `spec.md`, and ticket IDs stay stable.

## Indexes

`.plans/README.md`, `.plans/inbox/workspace.md`, and each record directory's `README.md` are link-only indexes with short labels. State, owner, and next action live in the records. An index entry grants no ownership and proves no completion.

Run every shared-record, lifecycle, and index edit through the lock script, with the workspace root, the session ID, and a short command. Keep work, model calls, and waits outside it.

```bash
~/.agents/skills/plan-spec/scripts/plan-index-lock "$root" "$session" \
	uv run --no-project python - <<'PY'
# read, check, and write the records here
PY
```

Call the script instead of inlining a lock, because an inline `rm -f` makes Codex ask for approval. On contention it exits 75 and prints the holder from `.plans/.index-write-lock/owner`. Leave pending links in your own record and retry later. Remove a lock only after confirming that its recorded process and session stopped, because age alone proves nothing.

## Working records

Workers follow `~/.agents/skills/ayvbrg-mode/references/progress-tracking.md`. Records live with their plan. Authorized work with no plan gets a minimal `plan.md` in `drafts`, or in `open` when it is already underway.

| Record | Path and writer |
| --- | --- |
| Decisions, assignments, position, delivery | `plan.md`, the main thread |
| Checklist, checks run, evidence links | `progress/<name>.md`, that session |
| Assignment | `briefs/<name>.md`, the sender before dispatch, then unchanged |
| Notes | `notes/<name>.md`, that session |
| Decision trail, when required | `decisions/<name>.tsv`, that session |

Link each record from its directory's `README.md`, and those from `plan.md`. Workers return results, and the main thread accepts them into `plan.md`. A changed assignment gets a new brief linked to the old one. Put the plan ID beside every plan link in briefs, messages, and handoffs, so the link still resolves after a move. Immutable records keep their old paths. Link evidence instead of copying it.

## Status vocabulary

Specs and tickets carry a `Status:` line. `ready-for-agent` is the triage label from `to-spec` and `to-tickets`, written as a line, not a GitHub label. Tickets then move through `blocked`, `in-progress`, and `done`. These lines are separate from the plan folder's state.

## Spec and tickets

`to-spec` writes the plan's `spec.md`, not an issue, with `Status: ready-for-agent` near the top and plan-spec's additions after its template. `to-tickets` writes `tickets/<NN>-<slug>.md` in dependency order inside the same plan folder, in place of its `.scratch/` example, each with `Spec: ../spec.md`, a `Status:` line, and `Blocked by: <ticket IDs>|none`. The frontier is the tickets whose blockers are done. A rerun keeps existing IDs, statuses, and evidence. Neither skill moves the plan, because `plan-write` does.

## Plan execution

`$ayvbrg-mode dispatch plan <slug-id>`, or `implement <slug-id>`, reads `plan.md`, claims the plan, and moves a `drafts` or `next` plan to `open`. Full-stop, or Full-send under a merge grant, takes the spec and tickets as its task graph. A plan with no tickets runs as one ticket with `plan.md` as its brief. Before spawning implementers, record the integration branch, base, acceptance, and checks in Delivery. Then record each ticket's head as it merges, and finally the PR, verified head, and verdict. The plan stays `open` until [plan-sync](../plan-sync/SKILL.md) confirms the gate.

## Inbox and handoffs

To reach another plan's main thread, write one immutable `.plans/inbox/<name>.md` with `From`, `To` (the recipient plan ID), `Date`, a plan link, and the requested action, then index it. The recipient records the outcome in its plan and replies with a new message when needed. The inbox reaches only threads that share this workspace, and anything outside it needs the user's authorization.

A handoff is an optional checkpoint for a session leaving work. Write `.plans/handoffs/<name>.md` with `From`, `To`, `Date`, `Why`, plan IDs, task handles, grants, dirty worktrees, evidence, and the first resume action, then index it in `.plans/handoffs/README.md`. The next main thread claims the plan per plan-spec with or without one.
