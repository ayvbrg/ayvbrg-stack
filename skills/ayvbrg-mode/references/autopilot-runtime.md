# Autopilot runtime

Use these tools for Autopilot, Autopilot-full, Autopilot-stack, and Orchestrate in Claude Code, Codex, or T3 Code. Arm hourly audits only for full/stack programs; Orchestrate selects its authorized wake cadence.

## Scope and dispatch

Within Autopilot-full, its lifecycle takes precedence over generic local delivery defaults. Each owner opens its PR early, runs Babysit in `drive` mode even for documentation changes, and merges only under steps 4 and 5. Opening a PR does not end the owner's assignment. The root retains verification, countersigns, and audits. Use Shipping's step 3 patch-id rule without transferring the merge to the root or serializing independent PRs. In Autopilot-stack the owner opens early, runs Babysit to STACK-READY, and never merges; the root alone changes topology after collecting the owner's write grant. These lifecycle overrides apply to the selected full/stack mode, including when Implement spec supplies its implementation. Plain Autopilot stops at verified delivery; Orchestrate keeps its scaled unit verification and declared delivery grant.

Dispatch through [Delegate](../../delegate/SKILL.md) for agent definitions, model selection, runner choice, worktree preferences, and result collection. Give each owner a separate worktree and branch. Include this playbook, this reference, the operator's grant and reserved items, and its complete assignment through that mode's delivery gate in the brief. Preserve each required child and verifier lane when selecting a runner. A runner that cannot support the required delegation or hourly wake leaves that capability unfilled; it does not waive the step.

Use the exposed tool schema at runtime. Record the target repository's verified remote-tracking `main` ref as `TRUNK_REF` for the merge checks.

## Owners and verification lanes

In T3 Code, use [T3 delegation](../../delegate/references/t3-code.md) to choose native agents or app-owned tasks. Use that reference's task IDs, completion handling, and cancellation rules for app-owned tasks. Keep each owner's required worktree isolation when selecting the transport. The provider-native tool mappings below apply only when Delegate selects that transport.

| Operation | Claude Code | Codex with `collaboration` tools |
| --- | --- | --- |
| Start a fresh owner or verifier | `Agent` with `subagent_type: "ayvbrg-agent"` and `run_in_background: true`. Use the selected role for a skill that explicitly names another definition. | `collaboration.spawn_agent` with `agent_type: "ayvbrg-agent"`, a fresh `task_name`, and a self-contained `message`. Use `fork_turns: "none"` when selecting explicit model or effort overrides. |
| Send a finding or verdict | `SendMessage`, addressing the recorded agent ID or name in `to`. A message can resume a completed subagent. | `collaboration.send_message` with `target` and `message` for a running agent. Use `collaboration.followup_task` for the same assignment when the agent is idle; `send_message` alone does not start a turn. |
| Inspect active agents | `ListAgents` when exposed. Filter to this program's recorded IDs; it can also list unrelated sessions. Always inspect owners' `children.tsv` files. | `collaboration.list_agents` for the current agent tree, plus every owner's `children.tsv`. |
| Collect results | Completion notification and `Read` on the returned output file. Use `TaskOutput` only where that collection tool is exposed. | `collaboration.wait_agent` waits for updates; messages and final reports arrive separately. Use `list_agents` for a state snapshot. |
| Stand down a stuck agent | Send the zero-writes instruction with `SendMessage`, then stop its recorded task or agent with `TaskStop`. | Send the zero-writes instruction with `collaboration.send_message`, then call `collaboration.interrupt_agent` on its `target`. |
| Run Git, GitHub CLI, and verification commands | `Bash`; use its returned task ID for background commands. | `exec_command`; collect a running `session_id` with `write_stdin`. In code mode, call them as `tools.exec_command` and `tools.write_stdin` through `functions.exec`. |

Claude's current [subagent documentation](https://code.claude.com/docs/en/sub-agents#let-subagents-spawn-their-own-subagents) permits nested agents subject to the session's depth and concurrency limits. Verify that the selected owner can launch its required children. [Tools reference](https://code.claude.com/docs/en/tools-reference) documents `Agent`, `SendMessage`, `ListAgents`, and `TaskStop`. `TaskList` is a task checklist, not an agent roster.

Some Codex sessions expose `spawn_agent`, `send_input`, `wait`, `resume_agent`, and `close_agent` instead. Use only the names and fields actually exposed. In that family, `send_input` with `interrupt: true` delivers an urgent hold, and `close_agent` stops the child. Do not mix the two tool families. The app's `create_thread`, `send_message_to_thread`, and `wait_threads` manage user chats; they are not substitutes for subagent tools.

For CLI or Herdr dispatch, use Delegate's existing [Claude Code](../../delegate/references/claude-cli.md), [Codex](../../delegate/references/codex-cli.md), and [Herdr](../../delegate/references/herdr.md) commands. Keep the owner conversation ID distinct from the shell task ID. Follow up in that same conversation for fixes and verdicts; start a fresh conversation for the next independent queue item.

Probe liveness through read-only runtime status and recorded side effects. Sending a message or resuming a task is not a status probe.

On an operator stop, send the zero-writes order to every owner and require it to reach every child. Suspend the audit schedule as described below. On a stuck-agent replacement, record the failed attempt immediately even if stopping fails. Dispatch its replacement at once, but preserve Delegate's single-writer boundary: an unconfirmed outgoing writer retains its files; the replacement uses a separate worktree until termination is established.

## Hourly audit

Choose one scheduler. For a T3 root with scheduler tools, use [T3 scheduled wakes](#t3-scheduled-wakes) with `everyMs: 3600000`, including Codex and Claude Code threads. Otherwise select the matching runtime below.

Arm the schedule only on the operator's go. Keep its ID with the program records. The prompt must run all of Autopilot-full step 6, or Autopilot-stack step 2 for a stack program, against the same program, queue, owner IDs, `decisions.tsv` files, and `children.tsv` files. Keep the hourly cadence independent of completion notifications. Notify the operator on meaningful changes, completion, failures, or required action; unchanged state still receives the full audit without a status message.

**Claude Code.** Use `/loop 1h <audit prompt>`, or invoke the bundled loop skill through `Skill` with `skill: "loop"` and `args: "1h <audit prompt>"`. Its fixed schedule uses `CronCreate`; inspect it with `CronList` and cancel it with `CronDelete`. If calling `CronCreate` directly, use an hourly five-field cron expression and a recurring task with the audit prompt. Keep the root session open. Scheduled prompts run between turns, and recurring tasks expire after seven days; renew an ongoing program before expiry. These are [Claude scheduling limits](https://code.claude.com/docs/en/scheduled-tasks), not permission to omit audits. Verify scheduler availability in the actual root, including a cloud root.

**Codex desktop.** Use `mcp__codex_app__automation_update`, exposed in code mode as `tools.mcp__codex_app__automation_update` through `functions.exec`. Create it with `mode: "create"`, `kind: "heartbeat"`, `destination: "thread"`, `status: "ACTIVE"`, a descriptive `name`, an hourly `rrule`, and the audit `prompt`. Omit `targetThreadId` to attach it to the current root chat. Inspect with `mode: "view"` and its returned `id`. To pause or remove it, inspect the tool's current update or delete schema and use that same ID, preserving the prompt and recurrence on updates. Check the result before claiming the schedule is armed or suspended. Reconcile recorded agent IDs with the live tree on each wake; an agent that cannot resume is replaced under step 6.

Codex CLI without the app heartbeat tool needs a supported scheduler that wakes the same root and can reach its owners. `/goal`, a blocking sleep, and `wait_agent` are not hourly schedulers. Report a missing scheduler as an unfilled step rather than silently dropping the audit or claiming that a one-turn wait schedules future work.

## T3 scheduled wakes

Use T3's `schedule_task` only for an authorized recurring run. First inspect `orchestrator_capabilities` for `features.scheduledTasks` and call `list_scheduled_tasks` to reuse a matching task. The [nightly tool definitions](https://github.com/pingdotgg/t3code/blob/37de6cbde65c/apps/server/src/mcp/toolkits/orchestrator/tools.ts) and the exposed schema define the available operations.

Create with the recurring task's `prompt`, a descriptive `title`, `bindToCurrentThread: true`, and a structured `schedule` object. For an hourly interval use `{ type: "interval", everyMs: 3600000 }`. Record the returned `scheduledTaskId`, `boundThreadId`, and `nextRunAt`. Verify the returned binding matches the root thread before reporting that the wake is armed.

Use `update_scheduled_task` with that ID to change the prompt or schedule, or set `enabled: false` to suspend it. Use `delete_scheduled_task` to remove it when the program ends. Confirm the resulting state through `list_scheduled_tasks`. Provider and runtime settings inherit from the bound thread. Reconcile task IDs and actual child liveness after a restart; a persistent schedule does not prove an earlier child survived.

## Playbook from trunk

The playbook lives in dotfiles, which can differ from the repository whose PRs the owners build. Record the canonical dotfiles checkout as `DOTFILES_ROOT`, its remote as `DOTFILES_REMOTE`, and its verified remote-tracking `main` ref as `DOTFILES_TRUNK` at startup. Record `PLAYBOOK_PATH` as the selected playbook's repository-relative path, such as `config/agents/skills/ayvbrg-mode/playbooks/autopilot-full.md` or `config/agents/skills/ayvbrg-mode/playbooks/autopilot-stack.md`. At each tick, fetch that checkout's trunk and read that playbook there:

```bash
git -C "$DOTFILES_ROOT" fetch "$DOTFILES_REMOTE" main
git -C "$DOTFILES_ROOT" show "$DOTFILES_TRUNK:$PLAYBOOK_PATH"
```

Read this runtime reference from the same trunk revision when its mapping changes. If the playbook has not yet landed on dotfiles trunk, report the missing trunk file; a working-tree copy does not satisfy the trunk-read requirement.
