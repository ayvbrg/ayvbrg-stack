---
name: plan-spec
description: Read the shared local plan folder layout, format, and lifecycle before capturing, writing, dispatching, or reconciling a plan.
---

# Plan contract

Every `plan-*` skill reads this file first. The project's `docs/agents/issue-tracker.md` owns naming, checks, and tracker operations. Current user instructions override saved approvals.

## Resolve the tracker

Follow the applicable `AGENTS.md` tracker pointer, including an enclosing workspace's explicit pointer from a product worktree. Otherwise use the working repository's `docs/agents/issue-tracker.md`. If missing, inspect enclosing `AGENTS.md` and `CLAUDE.md` maps for a workspace tracker before setup. Ask for the owning tracker when workspace ownership remains unclear; do not create a second tracker by inference. Run [init-ayvbrg-skills](../init-ayvbrg-skills/SKILL.md) only at the resolved owner with the requested tracker choice. Status stays read-only and reports missing setup instead.

Set `TRACKER` to the observed absolute path, then run:

```sh
cat "$TRACKER"
ROOT=$(cd "$(dirname "$TRACKER")/../.." && pwd -P)
```

Require `provider: plans` and `root: .scratch` in the owning tracker. Report a different contract as a setup mismatch; status never repairs it. Run `cd "$ROOT"` before the remaining commands.

Plans are retained local files in that project's `.scratch`, not the global skill directory. Preserve unrelated files.

## Files and state

```text
.scratch/<state>/<id>/
  plan.md
  map/
    map.md
    decisions/
  tickets/
  progress.md
```

The `.scratch` root also holds `README.md`, `notes.md`, `handoffs/`, and `retros/`. Each idea owns one folder, default `<project>-<area>-<outcome>`. Start with `plan.md` only; create other files when needed. Move the whole folder, preserving its ID and internal links. The parent folder owns lifecycle:

| Folder | Meaning |
| --- | --- |
| `drafts` | Ideas, open questions, and investigations, including investigations that conclude with no change. |
| `next` | Settled decisions written as an approved spec by `plan-write`. Tickets or dependencies may still delay dispatch. |
| `open` | Assigned work, including running, paused, blocked, or awaiting review and delivery. |
| `done` | The declared delivery gates have verified evidence. |
| `discarded` | Explicitly abandoned with a reason. Never satisfies a dependency. |

Only `<state>/<id>/plan.md` is a plan record and requires `type: Plan`. Maps, decisions, tickets, and unrelated scratch files are not additional plans. A decision's `open` state is separate from the plan's `open/` lifecycle.

One coordinator writes tracker files; workers return evidence. README indexes plans by lifecycle. Notes record the coordinator, observation time, blockers, and next action. Handoffs record the next coordinator, grants, active workers, evidence, and resume action.

## Plan format

A draft needs the first five fields, the request, and sources:

```yaml
---
type: Plan
title: Recover failed media downloads
id: example-chat-download-recovery
project: example
created: '2026-09-16'
blocked-by: []
operations: []
prs: []
---
```

A draft records Request, Surroundings, Sources, and Open questions. Preserve the user's wording and distinguish observed facts from hypotheses. It contains no invented decisions.

The human chooses Wayfinder or grilling and makes the design decisions. Agents gather facts and recommend answers, then wait. Investigation results alone never promote a draft.

[Plan-write](../plan-write/SKILL.md) calls [to-spec](../to-spec/SKILL.md), whose template owns the spec body. Keep capture evidence and map links in Further Notes. Require settled decisions, agreed test boundaries, valid dependencies, and `approval: {by: ..., at: ..., source: ...}` with real values before `next`. Spec approval grants no execution.

[To-tickets](../to-tickets/SKILL.md) owns the approved vertical-slice breakdown. The tracker defines one file per ticket and its states. Link tickets from Further Notes.

`operations` records grants from `implement`, `commit`, `push`, `pr`, `merge`, `deploy`, `monitor`, and `notify`. Empty means planning only; each operation needs a recorded user grant. `blocked-by` contains other plan IDs; `prs` contains canonical URLs.

[Work until done](../ayvbrg-mode/playbooks/work-until-done.md) executes approved specs and ticket graphs in `next/` or `open/` within those grants. Require `implement` and satisfied plan dependencies. Missing tickets return to `to-tickets`. Reconcile existing assignments against live worker state before resuming.

Before starting a `next/` plan, add `assignment: {id: ..., coordinator: ..., started: ...}` and record Delivery gates in `progress.md`. Move the whole folder to `open/` using the procedure below. Reuse open assignments. Record Progress with actual workers, verification commands and results, blockers, and next action; failed launches are blocked, not running.

[Plan-sync](../plan-sync/SKILL.md) reconciles delivery evidence and writes Resolution before closure. Reviewed PRs remain `open` until the declared local or published outcome is verified; merge never proves rollout.

## After writing

Run `rg --files --hidden --no-ignore .scratch -g '*.md' | sort`. Parse changed YAML, preserve unknown metadata, check one plan folder per ID, and reconcile index links and notes. Validate decision and ticket references separately from plan dependencies. Missing IDs, duplicates, or cycles block readiness or dispatch. Recheck source decisions; material changes need renewed approval and invalidate affected tickets.

Set `SOURCE` and `DEST` to observed absolute plan-directory paths. An existing directory can cause nesting, so run `test ! -e "$DEST" && test ! -L "$DEST" && mv -n "$SOURCE" "$DEST"`. Stop on failure. Verify the source disappeared and `DEST/plan.md` exists. Refresh outside links after moves. Use the file-edit tool for Markdown. Keep secrets and raw customer records out. No automatic commit, publication, or monitoring occurs.
