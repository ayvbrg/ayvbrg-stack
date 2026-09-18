---
name: plan-spec
description: Read the shared local plan folder layout, format, and lifecycle before capturing, writing, dispatching, or reconciling a plan.
---

# Plan contract

Every `plan-*` skill reads this file first. The project's `docs/agents/issue-tracker.md` owns naming, checks, and tracker operations. Interpret operation records through [Never block on the human](../principles/references/never-block-on-the-human.md). Current user instructions override saved records.

## Resolve the tracker

Use the absolute tracker and workspace root recorded in the launch brief, assignment, or handoff first. Otherwise follow the applicable `AGENTS.md` tracker pointer, including an enclosing workspace's pointer from a product worktree, then `docs/agents/issue-tracker.md`. If missing, inspect enclosing maps before running [init-ayvbrg-skills](../init-ayvbrg-skills/SKILL.md). Ask when ownership remains unclear; never infer a second tracker. Status reports missing setup without repairing it.

Set `TRACKER` to the observed absolute path, then run:

```sh
cat "$TRACKER"
ROOT=$(cd "$(dirname "$TRACKER")/../.." && pwd -P)
```

Require `provider: plans` and `root: docs/plans` in the owning tracker. Compare the derived root with any recorded workspace root; a mismatch stops writes. A tracker copy in a repository worktree does not replace the recorded root. Without an established shared root in a worktree, ask for it. Run `cd "$ROOT"` before the remaining commands.

Preserve durable plan and tracker records in the owning workspace. Follow its existing versioning policy. When none exists, keep shared plans, tickets, and progress as local durable files; exclude them from task-code staging and never discard them during worktree cleanup. Do not add ignore rules or commit private session notes automatically. Report uncommitted plan records separately from the code deliverable. If the canonical workspace itself will be removed, transfer the records and repair pointers before removal. A request to version shared plans includes them in the intended publication scope.

These are workspace files. Their location and lifecycle do not depend on Git. Setup does not move existing records or create a repository.

## Files and state

```text
docs/plans/<state>/<id>/
  plan.md
  map/map.md
  map/decisions/
  tickets/
  progress.md
```

`docs/plans/` also holds `README.md` and `retros/`. Session files use `docs/agents/internal/`, `inbox/`, and `handoffs/`; shared assets use root `media/<plan-id>/`. Each idea owns one folder, default `<project>-<area>-<outcome>`. Start with `plan.md`. Move its whole folder with the same ID:

| Folder      | Meaning                                                                                                          |
| ----------- | ---------------------------------------------------------------------------------------------------------------- |
| `drafts`    | Ideas, open questions, and investigations, including investigations that conclude with no change.                |
| `next`      | Settled decisions written as a ready spec by `plan-write`. Tickets or dependencies may still delay dispatch.    |
| `open`      | Reserved for dispatch or assigned, including launching, running, paused, blocked, or awaiting delivery.          |
| `done`      | The declared delivery gates have verified evidence.                                                              |
| `discarded` | Explicitly abandoned with a reason. Never satisfies a dependency.                                                |

Only `<state>/<id>/plan.md` is a plan record and requires `type: Plan`. Maps and tickets are not additional plans. Decision and ticket states are separate from plan lifecycle.

Read [Session ownership](references/sessions.md) for writes, inboxes, notes, and handoffs. README links the tracker and project docs. Discover queues from folders.

## Plan format

A draft needs these fields, the request, and sources. Record the actual session as coordinator:

```yaml
---
type: Plan
title: Recover failed media downloads
id: example-chat-download-recovery
project: example
created: "2026-09-16"
coordinator: <session-id>
blocked-by: []
operations: []
prs: []
---
```

A draft records Request, Surroundings, Sources, and Open questions. Preserve the user's wording and distinguish facts from hypotheses.

Use Wayfinder or grilling when the request calls for that planning or interview output. Agents may settle engineering choices from the request, repository evidence, and established conventions. Ask only for consequential intent that cannot be inferred or observed. Investigation results never promote a draft.

[Plan-write](../plan-write/SKILL.md) calls [to-spec](../to-spec/SKILL.md) for the spec body. Keep capture evidence and map links in Further Notes. Require settled decisions, observable tests, valid dependencies, and honest decision provenance before `next`. Record the actual user request or source separately from engineering choices the agent settled. Never describe an agent choice as user approval.

[To-tickets](../to-tickets/SKILL.md) owns the vertical-slice breakdown. The tracker defines one file per ticket and its states. Link tickets from Further Notes.

`operations` records which of `implement`, `commit`, `push`, `pr`, `merge`, `deploy`, `monitor`, and `notify` the request and governing delivery workflow cover. For each operation, record its source and limits. Derive ordinary prerequisites and delivery steps from the requested outcome when the field starts empty; an empty field is not a reason to stop an implementation request. Preserve user-reserved actions and higher-priority limits. `blocked-by` contains other plan IDs; `prs` contains canonical URLs.

[Plan-dispatch](../plan-dispatch/SKILL.md) owns explicitly selected graph execution. Focused work follows the recorded task playbook through Direct execution below. Its [launch procedure](../plan-dispatch/references/launch.md) reserves the plan, records operation scope and delivery gates, and starts a separate worker session when requested. Capture and status never launch workers.

[Plan-sync](../plan-sync/SKILL.md) verifies delivery and records Resolution before closure. Merge never proves rollout.

## Direct execution

A concise record can track focused implementation without a spec or ticket graph. Keep the standard metadata and capture evidence. Add the selected playbook, settled scope, acceptance criteria, verification requirements, and next action to `plan.md`. Record `execution: direct`; dispatched graphs use `execution: plan-dispatch`. For existing records without this field, determine the route from their assignment and actual execution history, not the presence of tickets.

Before implementation, require understood scope, satisfied plan dependencies, and request-derived operations. Write explicit Delivery gates in `progress.md` before starting, preserving any existing gates and evidence. Inspect ownership under [Session ownership](references/sessions.md). Resume a matching assignment without claiming twice. Another active or unknown owner keeps its claim; recovery requires evidence under that contract.

For an unassigned direct record, the coordinator atomically creates its `.claim` directory and records an assignment with a unique launch ID, coordinator and worker session IDs, observed host, start time, and launch state `running`. The current session is both coordinator and worker; this does not launch a new session. A failed claim creation requires inspection, not replacement. Move a captured `drafts` record to `open` with the collision-checked procedure below; an already prepared `next` record may move to `open` the same way. A recovered `open` record stays there. Direct activation does not require promotion through `next` or fabricated tickets.

The task playbook owns implementation and its required reviews. Update `progress.md` with decisions, checks, delivery evidence, blockers, and next action. Once execution ends, record its end time and assignment state `ended`, then use Plan-sync for closure. Plan-sync checks the record's acceptance criteria even when no tickets exist. Investigations with no implementation remain drafts.

## After writing

Run `rg --files --hidden --no-ignore docs/plans -g '*.md' | sort`. Parse changed YAML, preserve unknown metadata, and check one folder per plan ID. Validate decision and ticket references separately from plan dependencies. Missing IDs, duplicates, or cycles block readiness or dispatch. Material decision changes invalidate affected tickets. Resolve them from the request and evidence when possible; ask only when the intended behavior is unknowable.

Set `SOURCE` and `DEST` to observed absolute plan-directory paths. An existing directory can cause nesting, so run `test ! -e "$DEST" && test ! -L "$DEST" && mv -n "$SOURCE" "$DEST"`. Stop on failure. Verify the source disappeared and `DEST/plan.md` exists, then set `PLAN="$DEST"` for subsequent writes and claim cleanup. Refresh outside links after moves. Use the file-edit tool for Markdown. Keep secrets and raw customer records out. No automatic commit, publication, or monitoring occurs.
