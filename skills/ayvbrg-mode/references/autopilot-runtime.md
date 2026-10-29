# Autopilot runtime

Use this reference for full, stack, and program execution. [Delegate](../../delegate/SKILL.md) owns model selection, task transport, isolation, completion, and cancellation. The selected playbook owns delivery. Ordinary coding needs no scheduler or orchestration service.

## Scope and dispatch

Give each owner its complete assignment, the selected playbook, an isolated checkout, and the result location. Reuse the existing plan or work record. A workflow field does not add a permission checkpoint. The user's task and [Never Block on the Human](../../principle-never-block-on-the-human/SKILL.md) define scope.

Autopilot-full owners build through verified merge, with merging held until the root's final whole-scope review passes. Autopilot-stack owners build through STACK-READY and leave topology and final review to the root. On T3, children complete their current work and report PR state; they never watch PRs. The root handles native watches. After an event, it continues the PR in the released owner's existing worktree, first fetching and verifying the recorded PR branch and head SHA. A fresh delegated owner must start from that PR head, not the root's unrelated commit. Use delegation only when the host can bind that verified source; otherwise the root performs the follow-up in the existing worktree. Do not create a second PR or put child checkout setup in its task prompt. Elsewhere, the owner's attached process may continue its supported babysit loop.

## PR publication and waits

In T3, call `link_pull_request` with the full URL as the next tool call after creating, taking over, or pushing each PR. Link every affected stack layer. Report a failed link and continue the task.

For requested monitoring, or requested work waiting on checks or reviews, finish any branch update and push, call `watch_pull_request`, and yield. Re-arm after a later push or new monitoring request, even after an earlier unwatch. Read-only PR background references need no link or watch. Before final handback, call `unwatch_pull_request` for each active watch.

T3 PR waits use no bundled blocking watcher, sleep loop, `gh --watch`, Monitor, or scheduled polling. Delegated children return the PR URL, head, checks, and review state. The root owns any wait that remains.

Outside T3, use the bundled `scripts/watch-pr/watch-pr` through Babysit or Shipping. Keep the same attached task and collect its result. Host-provided goal tools require an explicit goal request.

## Periodic reconciliation

Long full or stack programs may use a supported recurring audit to reconcile queue records, receipts, branches, and unfinished work. Reuse an existing schedule for the program. Keep its handle with the work record and cancel it at completion or hold.

Use events for running tasks. In T3, follow each delegate's `next` and native PR-watch notifications. Do not create a schedule to poll those tasks or PRs. An unavailable scheduler does not block executable work; audit at completion events and before handback, and report the absence of persistent wake support.

For non-T3 Claude Code, use its exposed loop or cron tools when available. For Codex, use an exposed automation tool for a requested recurring run. Inspect the live schema rather than copying another harness's tool fields. A wait in the current session is not a durable schedule.

## T3 scheduled wakes

Use `schedule_task` only for a requested recurring task that is not delegate or PR polling. Inspect the live schema, reuse a matching schedule, and record its binding and next run. A request only to schedule creates the schedule without executing its prompt. Use the schedule's update or delete tool to suspend or end it.

## Playbook from trunk

Record the catalog source used by a long program. If its policy requires trunk refreshes, fetch the catalog repository's known remote and read the selected playbook from that ref, which may differ from the product repository. Reconcile policy changes with the task's current instructions. A missing published playbook is a source gap; continue with the recorded source and disclose it rather than discarding work.
