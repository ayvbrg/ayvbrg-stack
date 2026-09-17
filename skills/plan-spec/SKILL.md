---
name: plan-spec
description: Read the shared local plan layout, format, and lifecycle before capturing, specifying, dispatching, or reconciling a plan.
---

# Plan contract

Every `plan-*` skill reads this file first. It owns the portable format. The selected project's `docs/agents/issue-tracker.md` owns naming, checks, and tracker operations. Current user instructions override saved approvals.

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
.scratch/
  README.md
  notes.md
  drafts/
  next/
  open/
  done/
  discarded/
  handoffs/
  retros/
```

Use the tracker's filename convention, default `<project>-<area>-<outcome>.md`. Keep filename and ID unchanged across moves. The folder owns lifecycle. `drafts` holds unresolved work; `next` holds approved executable plans; `open` includes assigned, paused, blocked, and review-waiting work. `done` requires the declared delivery gates. `discarded` requires explicit abandonment and a reason, and never satisfies a dependency.

Only files in those five lifecycle folders are plan records. Validate their `type: Plan` metadata. Exclude other scratch files from plan ID, dependency, and index checks.

One coordinator writes plans, the README index, and notes. Workers return evidence. Notes record coordinator, observation time, blockers, and next action, not a second lifecycle. Handoffs record From, To, Date, Why, grants, workers, dirty worktrees, evidence, and first resume action.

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

An executable plan has Problem statement, Solution, Acceptance criteria, Implementation decisions, Testing decisions, Out of scope, Sources and open questions, Execution steps, Delivery, Progress, and Resolution headings. Preserve Wayfinder's map and decision headings in the same file.

[To spec](../to-spec/SKILL.md) fills that plan after Wayfinder or grilling settles the decisions. Before moving a draft to `next`, require concrete acceptance checks, exact commands with working directories and pass conditions, valid dependencies, no blocking product questions, and `approval: {by: ..., at: ..., source: ...}` with real values. Approval of a spec alone grants no execution.

`operations` records granted actions from `implement`, `commit`, `push`, `pr`, `merge`, `deploy`, `monitor`, and `notify`. Empty means planning only. Delivery records targets, environments, limits, and stopping point. `blocked-by` contains other plan IDs. `prs` contains canonical URLs.

Before `open`, add `assignment: {id: ..., coordinator: ..., started: ...}`. Progress records actual workers, worktrees, base/head SHAs, commands, results, blocker owner, last check, and next action. Failed launches are not running. Local-only outcomes may finish without PRs; publication outcomes require their declared merges. Merge never proves rollout.

## After writing

Run `rg --files --hidden --no-ignore .scratch -g '*.md' | sort`. Parse changed YAML, preserve unknown metadata, check one lifecycle file per ID, reconcile index links and notes, and validate missing or cyclic dependencies before readiness or dispatch.

For moves, set `SOURCE` and `DEST` to observed absolute paths. Require an absent destination, run `mv -n "$SOURCE" "$DEST"`, then verify the source disappeared and destination exists. Stop on a collision. Use the file-edit tool for Markdown. Store evidence under the project's artifact contract; keep secrets and raw customer records out of plans. No automatic commit, publication, or monitoring occurs.
