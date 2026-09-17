---
name: plan-spec
description: Read the shared local plan folder layout, format, and lifecycle before capturing, writing, dispatching, or reconciling a plan.
---

# Plan contract

Every `plan-*` skill reads this file first. The project's `docs/agents/issue-tracker.md` owns naming, checks, and tracker operations. Current user instructions override saved approvals.

## Resolve the tracker

Use the absolute tracker and workspace root recorded in the launch brief, assignment, or handoff first. Otherwise follow the applicable `AGENTS.md` tracker pointer, including an enclosing workspace's pointer from a product worktree, then `docs/agents/issue-tracker.md`. If missing, inspect enclosing maps before running [init-ayvbrg-skills](../init-ayvbrg-skills/SKILL.md). Ask when ownership remains unclear; never infer a second tracker. Status reports missing setup without repairing it.

Set `TRACKER` to the observed absolute path, then run:

```sh
cat "$TRACKER"
ROOT=$(cd "$(dirname "$TRACKER")/../.." && pwd -P)
```

Require `provider: plans` and `root: docs/plans` in the owning tracker. Compare the derived root with any recorded workspace root; a mismatch stops writes. A tracker copy in a repository worktree does not replace the recorded root. Without an established shared root in a worktree, ask for it. Run `cd "$ROOT"` before the remaining commands.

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
| `next`      | Settled decisions written as an approved spec by `plan-write`. Tickets or dependencies may still delay dispatch. |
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

The human chooses Wayfinder or grilling and makes design decisions. Agents gather facts and recommend answers. Investigation results never promote a draft.

[Plan-write](../plan-write/SKILL.md) calls [to-spec](../to-spec/SKILL.md) for the spec body. Keep capture evidence and map links in Further Notes. Require settled decisions, agreed tests, valid dependencies, and `approval: {by: ..., at: ..., source: ...}` before `next`. Approval grants no execution.

[To-tickets](../to-tickets/SKILL.md) owns the approved vertical-slice breakdown. The tracker defines one file per ticket and its states. Link tickets from Further Notes.

`operations` records grants from `implement`, `commit`, `push`, `pr`, `merge`, `deploy`, `monitor`, and `notify`. Empty means planning only; each operation needs a recorded user grant. `blocked-by` contains other plan IDs; `prs` contains canonical URLs.

[Plan-dispatch](../plan-dispatch/SKILL.md) owns execution. Its [launch procedure](../plan-dispatch/references/launch.md) reserves the plan, records grants and delivery gates, and starts a separate worker session. Capture, approval, and status never launch workers.

[Plan-sync](../plan-sync/SKILL.md) verifies delivery and records Resolution before closure. Merge never proves rollout.

## After writing

Run `rg --files --hidden --no-ignore docs/plans -g '*.md' | sort`. Parse changed YAML, preserve unknown metadata, and check one folder per plan ID. Validate decision and ticket references separately from plan dependencies. Missing IDs, duplicates, or cycles block readiness or dispatch. Material decision changes need renewed approval and invalidate affected tickets.

Set `SOURCE` and `DEST` to observed absolute plan-directory paths. An existing directory can cause nesting, so run `test ! -e "$DEST" && test ! -L "$DEST" && mv -n "$SOURCE" "$DEST"`. Stop on failure. Verify the source disappeared and `DEST/plan.md` exists, then set `PLAN="$DEST"` for subsequent writes and claim cleanup. Refresh outside links after moves. Use the file-edit tool for Markdown. Keep secrets and raw customer records out. No automatic commit, publication, or monitoring occurs.
