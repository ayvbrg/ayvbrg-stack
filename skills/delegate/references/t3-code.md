# T3 Code delegation

Use this only for authorized delegation in T3 Code, and read each tool's exposed schema.

## Select the transport

1. **Native child:** same-provider work that finishes in this turn with settings the native tool supports. Claude Code's `Agent` runs with `run_in_background: false`.
2. **`delegate_task`:** another provider, unsupported settings, background work, an isolated checkout, or an explicit request. Call `orchestrator_capabilities` once per thread first, and again only after an error or a user-named provider change.
3. **Checkout:** when the workspace's `docs/agents/worktrees.md` names a worktree script, create the child's worktree with that script, launch with `isolation: "shared"`, and give the absolute worktree path in the task. Otherwise, `isolation: "worktree"` lets T3 create and bind the child's checkout, with no checkout setup in shell or the prompt. Use `isolation: "shared"` without a worktree only when the write boundary allows it.

If T3 cannot serve the requested provider, model, or settings, report it unavailable and continue other work. A rejection never authorizes another model, provider, native tool, Workflow, or CLI. `create_threads` and `t3_thread_launch` are only for a new thread the user asked for.

## Dispatch

Pass a self-contained `task` with the brief's path, owned files, constraints, verification, and the `ayvbrg-agent` instructions, since T3 copies no history and `role` loads no definition. Set `target.providerInstanceId` and `target.model` from the catalog, and put effort and other settings in `target.options` using advertised IDs.

OpenAI delegates run on the default tier. For Codex, set the `serviceTier` option to `default` on every call, because the catalog defaults to `priority`. For Pi, which has no tier option, run `pi --no-session -p "/tier default" < /dev/null` before every call.

Use a fresh `clientRequestId` per assignment, reused only to retry that request. Keep the `taskId`, which differs from `childThreadId` and `childRunId`. Follow the returned `next`, finish independent work, and end the turn. Never poll with `task_status`, sleeps, watchers, Monitor, or ScheduleWakeup.

## Collect and release

When completion wakes the parent, read `task_status` for the `taskId` and collect its `summary`. A turn with `workState: "waiting_for_children"` or `hasPendingChildRuns: true` is unfinished.

Each review or re-check is a new `delegate_task` carrying the brief, prior findings, and open objections, never a `t3_thread_send`. Once ownership is released, the parent may fix a small finding from its own review; a reviewer's comments go to the worker untriaged.

Stop a replaced or unneeded task with `task_cancel`, never `t3_thread_interrupt` on a `childThreadId`. `cancel_requested` is not termination, so wait for completion delivery. Before another writer edits the scope, confirm a terminal state with no pending child runs and inspect partial edits.
