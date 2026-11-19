---
name: delegate
description: "Use when the user or an applicable workflow explicitly assigns a bounded task to a subagent, named model, or delegate role and needs the runner selected and its work accepted."
---

# Delegate

The caller names a role from [Delegate roles](../ayvbrg-mode/references/delegates.md), or a model with its parameters. Resolve the actual model and effort under [Agent role](#agent-role) and [Role values](#role-values) before drafting. Prepare the brief according to [Subagents](../ayvbrg-mode/SKILL.md#subagents) and [Prompt the selected model](#prompt-the-selected-model). Include the goal, owned files, constraints, completion criteria, and exact verification commands. Include any publication limit or user-reserved boundary under [Ownership](#ownership).

When the workspace has a local tracker, read its `docs/agents/issue-tracker.md` before writing the brief. Use its working-record path and naming rules. Pass the absolute tracker and plan paths to the delegate so its notes use the same store. For a changed assignment, link the follow-up brief to its predecessor. Write the brief to a file and pass its path. A delegate starts with no parent context, so every fact it needs is in the brief or behind a file pointer.

For tracked assignments, use [Progress tracking](../ayvbrg-mode/references/progress-tracking.md) to specify record ownership and the worker's required progress updates in the brief.

## Prompt the selected model

Apply the matching guidance to initial and successor briefs using the resolved model, including any fallback. Preserve the selected runner, parameters, and scope. For an unlisted model, use the shared brief contract above until its official guidance supports a specific adjustment.

When a workflow requires the same prompt across models, preserve that frozen prompt. Compare model-specific prompts only in a separately labeled prompt comparison.

<important if="you are drafting a brief for gpt-6.2-astra, gpt-6.2-sol, or another GPT-6 model">

Use the [GPT-6 prompting guide](https://developers.openai.com/api/docs/guides/latest-model/gpt-6-astra#prompting-best-practices) as a starting point. Its behavioral observations concern Astra. Check their effect on the selected Sol workload before treating them as proven improvements.

- Define the final deliverable and where authorized work ends. Distinguish a completed implementation with checks from a proposal or read-only assessment.
- Name the required checks and when verification ends. Expand checks only for new changes, failures, or unresolved concerns.
- Specify the result's format and evidence, and whether further delegation is authorized by the assignment.
- Preserve required workflow steps, but leave implementation choices open. Remove redundant procedures and unrelated reading from the brief, following [OpenAI's skill guidance](https://developers.openai.com/blog/rethinking-skills-and-prompts-for-gpt-6-astra).

</important>

<important if="you are drafting an unattended multistep brief for claude-opus-5-5">

Apply the [Opus 5.5 unattended-run guidance](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5-5#unattended-agentic-runs).

- State that progress reports are interim. Ask the worker to take its next available action in the same turn until the completion criteria hold or a concrete blocker prevents progress.
- Name the checklist or result artifact that shows remaining work. A text-only final turn does not establish completion while checklist items or started commands remain unfinished.
- Request progress at useful milestones, with findings and next actions. Avoid instructions to expose private reasoning as status.

</important>

<important if="you are coordinating claude-opus-5-5 delegates and can measure elapsed time">

Supply measured elapsed time in coordination messages. Include an advisory time budget only when the task has a defensible estimate. Evaluate quality before adopting a budget, and preserve required checks. When a hard limit is required, enforce it through a runner timeout. [Anthropic's timing guidance](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5-5#time-signals-for-multi-agent-harnesses) distinguishes time signals from effort settings. Keep effort selection under [Role values](#role-values).

</important>

## Upstream call fields

`Task` in an upstream workflow means a delegate dispatched here. Choose its transport through [Choose the runner](#choose-the-runner), rather than assuming a tool named `Task` exists. Preserve the requested role, model, parallelism, write boundary, and completion criteria. Resolve the agent definition through [Agent role](#agent-role), including when the upstream workflow says `generalPurpose`.

`readonly` describes the assignment's write boundary. Preserve required read-only MCP access. `run_in_background` means dispatch and later collect the result from the same running child. Use separate worktrees for concurrent writers, following [Worktree preferences](../../rules/worktrees.md). Include the canonical workspace and preferences file paths in each writer's brief. A cloud-only proof requires a real remote environment; a local fallback must be disclosed and cannot satisfy that requirement by assertion.

## Agent role

Default every delegate to `ayvbrg-agent`. Use another agent definition only when the orchestrator explicitly selects it. A model-table role such as `feature` or `swarm workers` selects the model and effort; it does not replace the agent definition. Retain a routed skill's role prompt in the assignment brief.

Use the installed [Codex](../../agents/codex) or [Claude Code](../../agents/claude-code) definition for the selected runner. Pi uses the Claude Code definition. For native Codex, pass `agent_type: "ayvbrg-agent"`. For native Claude Code, pass `subagent_type: "ayvbrg-agent"`. For Claude Code CLI, pass `--agent ayvbrg-agent`. For Pi, pass the definition body with `--append-system-prompt` as the [Pi runner](references/pi-cli.md#prepare-the-agent-definition) describes. Substitute another definition only for the orchestrator's explicit selection.

When the runner cannot load the selected definition, read that definition and include its full instructions in the brief before launch. Codex CLI requires this fallback because it has no named-agent flag. Pi has no named-agent flag either; its system-prompt file is the loaded definition. Preserve the selected model and effort. An `ayvbrg-agent` worker must read ayvbrg-mode's full `SKILL.md`, including its Principles index, before work. Record the selected definition or instruction fallback in the assignment brief. A missing definition leaves the assignment unfilled under the runner fallback policy.

Use the calling workflow's role name directly in the [model table](../ayvbrg-mode/references/delegates.md). Repeated role names form an ordered panel or pool. Candidate and reviewer panels use every member; judge pools choose one. A session model restriction overrides every row for that session without editing saved defaults. Resolve a compatible runner for the override instead of retaining an incompatible saved runner. An explicit session effort wins. Validate the selected settings against the runner and apply only a fallback permitted by its host and the assignment.

## Choose the runner

The saved runner selects the provider, not the dispatch transport. CLI, Herdr, and Rex routes support `pi`, `codex`, and `claude-code`. T3 Code can use other providers advertised by its live catalog for an explicit selection. Apply host routing restrictions first, then the first matching route below. Ordinary coding requires no delegation or T3 tools.

1. In T3 Code, use [T3 Code delegation](references/t3-code.md) for transport selection and lifecycle. Same-provider native children must finish in this turn with supported settings. Background work, isolated checkouts, other providers, and settings beyond native support use `delegate_task`. T3 rejection leaves the selection unavailable without an unasked fallback.
2. Outside T3, when `HERDR_ENV=1`, use [Herdr sessions](#herdr-sessions) for every delegate. Native subagents and headless CLI tasks are not fallbacks inside Herdr. If a pane cannot run the selected CLI, report the assignment unfilled.
3. Outside T3 and Herdr, when `REX_BLOCK` is set, use [Rex sessions](#rex-sessions) for every delegate under the same terms: no native or headless fallback.
4. Otherwise, when the parent is Codex or Claude Code and the delegate uses that same harness, prefer its native subagent tool. A `pi` delegate has no native route and uses step 5. Use Codex's `spawn_agent` or Claude Code's `Agent` tool. Inspect the exposed schema for the selected agent, model, and parameters. If native dispatch is unavailable or cannot serve that selection, use step 5.
5. For cross-provider delegation or unavailable native dispatch, use [CLI tasks](#cli-tasks). Read the [Pi](references/pi-cli.md), [Codex CLI](references/codex-cli.md), or [Claude Code CLI](references/claude-cli.md) reference for the selected runner. Keep the process attached to the parent's task execution tool and collect that same task when it finishes.

Outside T3, if a requested model is unavailable, inspect the selected runner's current catalog or rejection. Follow the calling skill's permitted fallback and prefer a supported equivalent from the same family at the closest reasoning tier. Preserve the required count. Report the requested and actual model, effort, and reason. Respect explicit session model restrictions. Route a substitute through the same rules above, including the Herdr and Rex pane requirements. If no permitted runner can complete the assignment, report it unfilled. Keep a failed attempt's evidence before retrying. A runtime transport failure is not a completed assessment.

For review assignments, preserve the required number of completed independent assessments. If a reviewer fails before completing its assessment, collect the failure, close the attempt, and dispatch a fresh reviewer with the same frozen candidate and brief when the host and assignment permit that selection. Keep each review separate from implementation and from the other reviewers' findings. A completed review that finds defects counts as a completed assessment; its verdict is not a reason to replace it. Substitutes may use the same model family as another reviewer unless the workflow requires a particular family or fixed model for a controlled comparison. Disclose any reduced model diversity without claiming cross-family corroboration. If a working substitute that satisfies the assignment is unavailable, keep the review incomplete and continue independent work.

### Herdr sessions

Run delegates as interactive agent TUIs in Herdr panes so the user can watch and step in. Follow the [shared Herdr procedure](references/herdr.md), then the selected runner's Herdr section. Use this branch in place of native subagents or headless background agents; only the completion wait runs in the background. If Herdr cannot run the selected runner interactively, report the assignment unfilled.

### Rex sessions

Run delegates as interactive agent TUIs in Rex panes, as in [Herdr sessions](#herdr-sessions). Follow the [shared Rex procedure](references/rex.md), then the selected runner's Rex section. Only the completion wait runs in the background. If Rex cannot run the selected runner interactively, report the assignment unfilled.

### CLI tasks

Use the parent's task execution tools to launch the selected CLI. Inspect their exposed schemas before calling them. The tool names differ by harness.

| Parent | Launch | Collect the same task |
| --- | --- | --- |
| Codex | `exec_command` with a short `yield_time_ms` | If it returns a running `session_id`, poll that ID with `write_stdin`. |
| Claude Code | `Bash` with `run_in_background: true` | Wait for completion, then `Read` the returned output file. Use `TaskStop` when abandoning the task ID. |

Use the tool names and namespaces exposed by the host. Codex desktop exposes its execution tools through `functions.exec`. An absent execution tool leaves the assignment unfilled. Older Claude Code versions expose `TaskOutput` for collecting background results.

Run [Pi](references/pi-cli.md) for a `pi` delegate, [Codex CLI](references/codex-cli.md) for a `codex` delegate, and [Claude Code CLI](references/claude-cli.md) for a `claude-code` delegate. Background the enclosing task through the host's tools rather than detaching the CLI with shell `&`. Keep its task or session ID and result files. Collect the original process before accepting its result or starting a replacement.

### Role values

The registry records exact **Model**, **Parameters**, and **Runner** columns. Pass the model ID unchanged and apply the recorded effort and flags separately. `no effort override` means omit the effort parameter; it does not mean low effort. Honor `fast true` only on a Claude runner that supports that flag. Run every OpenAI delegate on the default tier, whether or not the row sets `fast true`. Pi applies it through `PI_SERVICE_TIER=default` on CLI, Herdr, and Rex routes, and through a saved `/tier default` in T3 Code. Codex applies it through `service_tier = "default"` in its agent files, `-c service_tier="default"` on CLI, Herdr, and Rex routes, and the `serviceTier` option `default` in T3 Code. Pi model IDs carry their provider, such as `openai/gpt-6.2-sol`; pass them unchanged to `--model` and pass effort through `--thinking`. For a Claude row with `thinking adaptive`, use the CLI's model-native adaptive thinking and pass its effort through `--effort`; check the active configuration before claiming that setting ran. Do not infer another runner from a model's family when the row already names one.

The registry's runner selects Pi, Codex, or Claude Code. [Choose the runner](#choose-the-runner) selects Herdr, provider-native dispatch, T3-owned dispatch, or a CLI task. Each route loads the definition selected by [Agent role](#agent-role). Model, effort, and fast settings must match the selected row, except that OpenAI delegates on Pi and Codex always run on the default tier. All three CLIs load the installed shared instructions.

`inherit-parent` and `auto` resolve to the parent's model and effort. Omit the native overrides; for an external Pi or Codex CLI run, pass the actual resolved parent values so its own defaults do not change the selection. Keep the assignment unfilled when those values are unknown or unavailable. A job with no saved row needs a recorded task-specific selection.

Validate the model and effort against the runner before dispatch. Use the native tool's exposed schema or the installed CLI's help and available model selection. Treat an actual model or effort rejection as evidence of unavailability. The saved model table records intent; it does not prove current runner support.

A model the runner does not carry, an effort it does not accept, or a missing runner credential is an unavailable assignment. Report it and follow the host-specific policy in [Choose the runner](#choose-the-runner). Preserve exact selections unless a substitution is permitted.

### Codex subagents

Use native subagents only when [Choose the runner](#choose-the-runner) selects that route. Delegation requires a user request or an applicable workflow instruction. A new top-level app thread requires an explicit user request.

Pass an exact model ID advertised by the exposed subagent tool. Treat an actual rejection as evidence and follow the host-specific runner policy. Validate reasoning levels under [Role values](#role-values).

Use the caller's effort override or the job's explicit table setting. If neither supplies effort, use the runner's documented model default. Do not introduce a separate personal effort policy.

A named role must not silently override the requested model or effort. If the host's fixed role settings conflict, load that role's instructions into an `ayvbrg-agent` delegate while preserving the selected model and effort. Set `fork_turns: "none"` when supported and pass a self-contained brief. Preserve further skill calls required by the upstream role; do not add a blanket leaf restriction.

Include the task, model, and effort in the agent name. With this tool's lowercase-letter, digit, and underscore constraint, use names such as `auth_scan_gpt_6_1_sol_high`. In user-facing updates, use `auth_scan (GPT 6.1 Sol - high)`. When the runner exposes a free-form display name, use that readable form there too. Label inherited settings as inherited when their resolved values are unavailable. Report any fallback so the original label is not mistaken for the model that ran.

- Set `agent_type` to the definition selected by [Agent role](#agent-role) when the native tool supports it. Otherwise include that definition's instructions in the brief and omit `agent_type`.
- After collecting a completed or failed delegate's result, mark it done with the lifecycle tool available in the session. In Codex sessions exposing `interrupt_agent`, call it for the finished child. Use `close_agent` when that is the provided lifecycle tool.

### Claude Code subagents

Use native dispatch only when [Choose the runner](#choose-the-runner) selects that route. Claude Code's tool is `Agent`, formerly `Task`. Inspect the exposed schema before selecting parameters. [Agent role](#agent-role) owns `subagent_type`.

Preserve the selected model and effort. In T3, native `Agent` must use `run_in_background: false` and finish in this turn. Outside T3, for a background delegate, wait for completion and `Read` its returned output file. Use `TaskOutput` when that is the exposed collection tool, and `TaskStop` when abandoning the task. Apply [Accept](#accept).

## Ownership

- Each file has one writer, and each concurrent writer gets its own worktree.
- The calling skill determines whether the assignment is a leaf or may call other skills. The parent integrates every result.
- State the target branches, PRs, or services, any user-reserved boundaries, and whether the delegate or parent owns publication. The publication owner follows [Opening a PR](../ayvbrg-mode/playbooks/opening-a-pr.md). An edits-only or read-only delegate returns its result to the parent within that limit.
- Carry the requested task and its limits into the brief under [Never block on the human](../principle-never-block-on-the-human/SKILL.md). Execute assigned steps without new permission checkpoints. A leaf returns work outside its assignment to the parent while completing independent assigned work.

## Fresh versus resumed work

Start each independent work order and independent assessment in a fresh agent or CLI conversation with a self-contained brief. Resume only a follow-up to the same assignment after collecting its previous turn. Retain the agent definition, resolved settings, workspace, and IDs needed to collect or continue the assignment. A shell `session_id` or Bash task ID collects a process; it is not a Pi session ID, Codex thread ID, or Claude conversation UUID.

Use the recorded native agent ID for a follow-up when its lifecycle supports it. For CLI follow-ups, use [Pi resume](references/pi-cli.md#resume-the-assignment), [Codex resume](references/codex-cli.md#resume-the-assignment), or [Claude Code resume](references/claude-cli.md#resume-the-assignment) with the explicit session or conversation ID. Preserve the selected settings and write boundary. Pass the correction and required verification in a linked follow-up brief, with fresh result and log paths.

For T3-owned tasks, follow [T3 lifecycle](references/t3-code.md#collect-and-release). A child thread ID does not resume a delegated task.

After an interruption, lost directives, saturated context, or a resume that cannot load its conversation, inspect partial work and start a fresh delegate with consolidated scope and current evidence. Diagnose failed attempts under [Failure diagnosis](#failure-diagnosis) before choosing a corrected retry or a fresh replacement. A usage error can retry with the corrected command against the same assignment. Apply [Writer handoff](#writer-handoff) before either continuation or replacement.

## Writer handoff

Before the parent or a successor writes a delegate's files, collect the outgoing turn and establish that it has stopped writing. A completed report or an existing result file alone does not release ownership.

- Native Codex or Claude Code uses the exposed completion and lifecycle tools. If abandoning a running agent, stop it and collect the terminal state before transfer.
- A CLI task must have exited. For cancellation, stop only the recorded owned task or process and wait for its termination. Keep its exit status and logs. If the host cannot establish termination, leave the files with the outgoing writer and keep the transfer blocked.
- A Herdr or Rex delegate must reach a settled state and its owned pane must close before the next writer takes over. Inspect partial edits on abandoned runs and retain their evidence.
- A T3-owned delegate must satisfy [T3 lifecycle](references/t3-code.md#collect-and-release), including any pending child-thread runs.

Once the outgoing writer has stopped, inspect its diff and partial actions before the parent or one successor takes over. Update the existing progress record when the assignment is tracked. A follow-up turn must not overlap the new owner's edits.

## Failure diagnosis

Before retrying, collect the failed attempt's task state, exit status, stderr, final stream events, and partial diff. Distinguish a failed launch or transport from a completed assessment that found defects. Inspect the log tail with secrets redacted. Change the identified cause before retrying.

| Evidence | Next action |
| --- | --- |
| Unknown flag or usage error | Check installed help for that exact subcommand and correct the command. Codex resume has different flags from fresh exec. |
| Authentication failure | Check `pi auth check --provider openai`, `codex login status`, or `claude auth status`. Report missing access without exposing credentials or changing the provider. |
| Unsupported model, effort, or tier | Validate the actual rejection and follow Choose the runner. A Pi tier refusal names the model and tier; change neither without a permitted substitution. T3 preserves the unavailable selection without an unasked substitution. |
| Connection failure or exhausted reconnects | Verify the configured endpoint or local listener without printing secrets. Retain the transport failure; retry only after its cause changes. |
| Missing, stale, or unsuccessful terminal result | Leave the assignment incomplete. Inspect this attempt's events and output paths; an earlier reply cannot satisfy it. |
| Resume cannot load its conversation | Preserve the failed resume evidence and partial work. Release the writer and start a fresh self-contained assignment. |

Report the cause, attempted correction, actual runner settings, and unresolved work. Repeated unchanged failures stay unfilled while independent work continues.

## Accept

Read the final reply, inspect the diff, and run the brief's verification commands yourself. The parent owns acceptance. A finished run and a confident final message are evidence, not acceptance.

For tracked assignments, complete [result acceptance](../ayvbrg-mode/references/progress-tracking.md#accept-results) before treating the assignment as complete or advancing its dependents.
