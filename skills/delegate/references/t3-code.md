# T3 Code delegation

Use this route when the current session exposes T3's `orchestrator_capabilities` and `delegate_task`. Use the namespace actually exposed by the host. The installed app alone does not establish tool access.

## Select the transport

1. Call `orchestrator_capabilities`. Resolve the requested runner to a provider instance and the exact model in its live catalog. Preserve explicit model selections and the shared model table's defaults. Read the instance's child-task flags, constraints, and model option descriptors.
2. Prefer the provider's native subagent tool for same-provider work when it supports the selected model, parameters, and workspace. An explicit request for a T3-owned child selects `delegate_task` instead.
3. Use `delegate_task` for cross-provider work or when the native tool cannot serve the selection. Require `features.appOwnedSubagents`, `canRunChildTask`, and, for a different provider, `canRunCrossProviderChildTask`.
4. Preserve the assigned workspace. T3-owned children inherit the parent's project, branch, and checkout. The checked schema has no workspace override. For an isolated writer, use the selected provider's CLI route from [Delegate](../SKILL.md#cli-tasks), unless the exposed native tool can supply the required workspace. A task prompt that asks the child to change directories does not change T3's thread workspace.

Other catalog providers are available only through a compatible T3 route and an explicit model selection. For a provider without an installed role definition, include the selected role's full instructions in the brief. Apply [Delegate's fallback policy](../SKILL.md#choose-the-runner) if the model, options, credentials, or workspace cannot be served.

`create_threads` and `t3_thread_launch` create ordinary top-level conversations. Use them only when the user requests separate conversations. They do not satisfy a delegated-child assignment.

## Dispatch

Pass a self-contained `task` with the brief's absolute path, owned files, and required context pointers. T3 copies no parent conversation history. Include the selected agent definition's full instructions in that brief. The tool's `role` classifies the task, such as `review` or `implementation`; it does not load `ayvbrg-agent`.

Set `target.providerInstanceId` and `target.model` from the live catalog. Translate effort and other requested settings through that model's advertised `target.options` IDs and values. The accepted forms are `[{ id, value }]` and `{ id: value }`. Options inherit only for the same provider and model. If the requested setting has no supported mapping, use the fallback policy instead of claiming it ran.

Keep `runtimeMode` and `interactionMode` inherited unless the assignment requires an authorized supported override. Use a fresh `clientRequestId` for each assignment or review round, and reuse that ID for retries of the same request. Record `taskId`, `childThreadId`, and `childRunId` separately with the provider, model, options, and workspace.

Prefer `mode: "async"`. Continue independent work, then yield when only the child remains. T3 delivers a completion notification to the parent. Use `task_status` when the result is needed during an active turn, rather than adding a polling watcher. For `mode: "wait"`, `timeoutMs` limits the parent's wait. `waitTimedOut` leaves the child running; collect that same `taskId`.

## Collect and release

Read `task_status` with the recorded `taskId`. A terminal turn with `workState: "waiting_for_children"` is unfinished. Collect the published `summary` when the task reaches `result_available`, then apply [Accept](../SKILL.md#accept). Reading the terminal result acknowledges automatic delivery.

For a new delegated review round, call `delegate_task` again with the original brief, previous findings, responses, and unresolved objections. Use a new request ID and task ID. `t3_thread_send` starts or steers thread turns; it does not reopen the original task or create another delegated result.

Before transferring write ownership, verify the task is terminal and `hasPendingChildRuns` is false. Cancel an active task with `task_cancel`, then confirm termination with `task_status`. Cancellation of a terminal task disposes delivery but does not stop later child-thread runs. If such a run remains, use `t3_thread_interrupt` and `t3_thread_wait` on that recorded child thread and run, then recheck pending work. Retain partial edits and failure evidence before replacement.

## Source contract

Checked against installed nightly `0.0.46-nightly.20261005.2667`, commit `37de6cbde65c`. Recheck the exposed schema when the nightly changes. The [tool definitions](https://github.com/pingdotgg/t3code/blob/37de6cbde65c/apps/server/src/mcp/toolkits/orchestrator/tools.ts), [input and result contracts](https://github.com/pingdotgg/t3code/blob/37de6cbde65c/packages/contracts/src/orchestratorMcp.ts), and [service implementation](https://github.com/pingdotgg/t3code/blob/37de6cbde65c/apps/server/src/mcp/OrchestratorMcpService.ts) own the API details.
