# T3 Code delegation

Ordinary coding needs no T3 tools. Use this route only for authorized delegation in T3 Code. Discover tools by their exposed names and schemas, including tools loaded later. Consult the relevant tool contract rather than loading the full T3 manual by default.

## Select the transport

1. Use a provider-native child only for same-provider work that finishes in this turn and whose model, settings, and workspace the native tool supports. Claude Code's native `Agent` runs with `run_in_background: false`. An explicit `delegate_task` request selects T3 instead.
2. Use `delegate_task` for another provider, requested settings the native tool cannot serve, background work, or an isolated checkout. Before the first call, call `orchestrator_capabilities` once per thread. Refresh only after an error or a user-named provider change. Resolve the exact provider instance, model, option descriptors, and child-task support from that catalog.
3. For a separate checkout, pass `isolation: "worktree"`. T3 creates and binds the child's checkout. Keep checkout setup out of shell commands and the task prompt. Use `isolation: "shared"` only when sharing the checkout fits the assignment's write boundary.

Preserve the requested provider, model, and user settings. If T3 cannot serve them, report the unavailable selection and continue independent work. A rejection does not authorize switching models, providers, native tools, Workflow, or CLIs. This host rule overrides Delegate's general fallback policy.

`create_threads` and `t3_thread_launch` create top-level conversations only when the user asks for a new thread. A request for a subagent, delegate, or parallel work uses child delegation.

## Dispatch

Pass a self-contained `task` with the brief's absolute path, owned files, constraints, verification, and required context pointers. T3 copies no parent history. Include the selected agent definition's instructions in the brief. The tool's `role` classifies the task, such as `review` or `implementation`; it does not load `ayvbrg-agent`.

Set `target.providerInstanceId` and `target.model` from the catalog. Put effort and other selected settings in `target.options` using advertised IDs and values. The exposed schema accepts `[{ id, value }]` or `{ id: value }`. Options inherit only for the same provider and model. An unsupported setting leaves the selection unavailable.

Run every OpenAI delegate on the fast tier. For a Codex delegate, set the `serviceTier` option to `priority`, the catalog's fast tier, on every `delegate_task` call. For a Pi delegate, set the fast tier before every `delegate_task` call:

```bash
pi --no-session -p "/tier fast" < /dev/null
```

T3 exposes no tier option for Pi and passes no `PI_SERVICE_TIER`, so the child uses the tier saved by `/tier`. Delegates on the default tier do not work through the service-tier extension. The command saves the choice and exits without a model call. It also switches interactive Pi sessions to the fast tier.

Keep `runtimeMode` and `interactionMode` inherited unless the assignment requires an authorized supported override. Use a fresh `clientRequestId` for each assignment or review round, and reuse it only when retrying that request. Retain `taskId` for lifecycle calls and distinguish it from `childThreadId` and `childRunId`.

Follow the running task's returned `next`. When completion will wake the parent, finish independent work and end the turn. Do not poll with `task_status`, sleeps, watchers, Monitor, or ScheduleWakeup. A `mode: "wait"` timeout leaves the child running; follow its `next` rather than launching a replacement.

## Collect and release

After completion wakes the parent, read `task_status` with the recorded `taskId` and collect its `summary`. A finished turn with `workState: "waiting_for_children"` or `hasPendingChildRuns: true` is unfinished. Apply [Accept](../SKILL.md#accept) when the result is available and the writer has stopped.

Every delegated review or re-check is a new `delegate_task` with the brief, prior findings, responses, and unresolved objections. `t3_thread_send` does not create a new delegated result. Fix small findings in the parent once write ownership is released instead of starting another review task for them.

Use `task_cancel` for a task that is replaced, no longer needed, or abandoned. It stops running and queued turns, delegates, and later runs in that child thread. Never use `t3_thread_interrupt` on a `childThreadId`. A `cancel_requested` response is not proof of termination. Wait for completion delivery before reading terminal status. Before another writer edits the scope, establish terminal state and no pending child runs, then inspect partial edits and retain failure evidence. If termination is not established, keep ownership with the outgoing writer.

## Source contract

Checked against the T3 host instructions and exposed `orchestrator_capabilities`, `delegate_task`, `task_status`, and `task_cancel` schemas on 2026-10-27. These live contracts supersede the older nightly API assumptions. Recheck the relevant schema when it changes.
