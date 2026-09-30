---
name: delegate
description: "Use when the user or an applicable workflow explicitly assigns a bounded task to a subagent, named model, or delegate role and needs the runner selected and its work accepted."
---

# Delegate

The caller names a role from [Delegate roles](../ayvbrg-mode/references/delegates.md), or a model with its parameters. Prepare the brief according to [Subagents](../ayvbrg-mode/SKILL.md#subagents). Include the goal, owned files, constraints, completion criteria, and exact verification commands. Include the authorized operations, their targets, and any user-reserved boundaries under [Ownership](#ownership).

When the workspace has a local tracker, read its `docs/agents/issue-tracker.md` before writing the brief. Use its working-record path and naming rules. Pass the absolute tracker and plan paths to the delegate so its notes use the same store. Keep the dispatched brief unchanged; write a linked successor brief for a revised assignment. Write the brief to a file and pass its path. A delegate starts with no parent context, so every fact it needs is in the brief or behind a file pointer.

For tracked assignments, use [Progress tracking](../ayvbrg-mode/references/progress-tracking.md) to specify record ownership and the worker's required progress updates in the brief.

## Upstream call fields

`Task` in an upstream workflow means a subagent dispatched here, not a required tool name. Preserve the requested role, model, parallelism, write boundary, and completion criteria while using the current API. Resolve the agent definition through [Agent role](#agent-role), including when the upstream workflow says `generalPurpose`.

`readonly` describes the assignment's write boundary. Preserve required read-only MCP access without assuming Cursor's permission-mode behavior. `run_in_background` means dispatch and later collect the result from the same running child. Use separate worktrees for concurrent writers. A cloud-only proof requires a real remote environment; a local fallback must be disclosed and cannot satisfy that requirement by assertion.

## Agent role

For an ordinary worker delegated by an ayvbrg-mode coordinator, select `ayvbrg-agent`. A model-table role such as `feature` or `implement-spec implementer` selects the model and effort; it does not replace the agent definition. Preserve a specialized agent or routed skill's own role prompt when the assignment requires one.

For a routed skill without a named agent definition, use `ayvbrg-agent` as the runner definition. Retain the routed skill's role prompt and model selection in the assignment.

Use the installed [Codex](../../agents/codex) or [Claude Code](../../agents/claude-code) definition for the selected runner. For native Codex, pass `agent_type: "ayvbrg-agent"` for ordinary mode workers. For Claude Code, pass `--agent ayvbrg-agent`.

When the runner cannot load the selected definition, read that definition and include its full instructions in the brief before launch. This applies to Codex CLI and Cursor SDK too. Preserve the selected model and effort. An ordinary mode worker must read ayvbrg-mode's full `SKILL.md`, including its Principles index, before work. Record the selected definition or instruction fallback in the assignment brief. A missing definition leaves the assignment unfilled under the runner fallback policy.

Use the calling workflow's role name directly in the [model table](../ayvbrg-mode/references/delegates.md). Repeated role names form an ordered panel or pool. Candidate and reviewer panels use every member; judge pools choose one. A session model restriction overrides every row for that session without editing saved defaults. Resolve a compatible runner for the override instead of retaining an incompatible saved runner. An explicit session effort wins; otherwise validate the saved effort and report any supported-effort substitution before dispatch.

## Choose the runner

Check `HERDR_ENV` first. When it is `1`, use [Herdr sessions](#herdr-sessions) instead of the runner order below. When it is unset, keep the existing runner selection.

1. **Native subagent for a Codex row.** Inspect the current harness's subagent tool. When it accepts the requested model, spawn the delegate there with the model and supported parameters. For Codex, follow [Codex subagents](#codex-subagents). Leave unrelated fields at their defaults. A model's presence in the app picker alone does not establish native subagent support.
2. **External runner.** When the row explicitly selects an external runner, or native Codex cannot serve a Codex row, read the reference for that runner and follow it in full. Each runner has host-level authority and no approval prompts. Keep its process attached, and when the harness backgrounds it, wait on that same process rather than starting a second one because output paused.
   - [Codex CLI](references/codex-cli.md) for GPT models and enabled codex-router models when native spawning is unavailable.
   - [Claude Code CLI](references/claude-cli.md) for `claude-*` ids and their aliases.
   - [Cursor SDK](references/cursor-sdk.md) for `grok-*`.
3. **Fallback.** If a requested slug is unavailable, inspect the runner's current catalog or rejection and prefer a supported equivalent from the same family at the closest reasoning tier, following the calling skill's fallback. Preserve its required count. Report requested and actual model, effort, and the reason. Respect explicit session model restrictions; do not substitute outside them. If no permitted runner can complete the assignment, report it unfilled. A runtime transport failure is not a completed assessment. Keep the failed attempt's evidence before retrying.

For review assignments, preserve the required number of completed independent assessments. If a reviewer fails before completing its assessment, collect the failure, close the attempt, and dispatch a fresh substitute with the same frozen candidate and brief. Keep each review separate from implementation and from the other reviewers' findings. A completed review that finds defects counts as a completed assessment; its verdict is not a reason to replace it. Substitutes may use the same model family as another reviewer unless the workflow requires a particular family or fixed model for a controlled comparison. Disclose any reduced model diversity without claiming cross-family corroboration. If a working substitute that satisfies the assignment is unavailable, keep the review incomplete and continue independent work.

### Herdr sessions

Run delegates as interactive agent TUIs in Herdr panes so the user can watch and step in. Follow the [shared Herdr procedure](references/herdr.md), then the selected runner's Herdr section. Use this branch in place of native subagents or headless background agents; only the completion wait runs in the background. If Herdr cannot run the selected runner interactively, report the assignment unfilled.

### Role values

The registry records exact **Model**, **Parameters**, and **Runner** columns. Pass the model ID unchanged and apply the recorded effort and flags separately. `no effort override` means omit the effort parameter; it does not mean low effort. Honor `fast true` only on a runner that supports that flag. For a Claude row with `thinking adaptive`, use the CLI's model-native adaptive thinking and pass its effort through `--effort`; check the active configuration before claiming that setting ran. Do not infer another runner from a model's family when the row already names one.

`codex` means native Codex subagents first, then the [Codex CLI](references/codex-cli.md) when native dispatch cannot serve the selection. `claude-code` uses the [Claude Code CLI runner](references/claude-cli.md). `cursor` uses the [Cursor SDK runner](references/cursor-sdk.md). Each runner loads the definition selected by [Agent role](#agent-role). Read the selected reference before launch. Model, effort, and fast settings must match the selected row. Codex and Claude Code both load the installed shared catalog; a Claude main agent can dispatch a Codex row through Codex CLI, and a Codex main agent can dispatch a Claude row through Claude Code CLI.

`inherit-parent` and `auto` resolve to the parent's model and effort. Omit the native overrides; for an external Codex CLI run, pass the actual resolved parent values so its own defaults do not change the selection. Keep the assignment unfilled when those values are unknown or unavailable. A job with no saved row needs a recorded task-specific selection.

Validate the model and effort against the runner before dispatch. Confirm native support from the subagent tool's schema, the runner's live catalog, or the router catalog:

```bash
jq -r '.models[] | select(.slug == "<slug>") | .supported_reasoning_levels[].effort' ~/.codex/codex-router/merged-models.json
```

A model the runner does not carry, an effort it does not accept, or a missing runner credential is an unavailable assignment. Report it and use the fallback in [Choose the runner](#choose-the-runner) instead of passing an ID the runner rejects.

### Codex subagents

Use native subagents for bounded work within the current task. Creating a separate app task requires an explicit user request. Delegation still requires a user request or an applicable workflow instruction.

Pass an exact model ID that the subagent tool advertises or that the router catalog carries. A catalog route is a candidate, not proof of native support; inspect an actual rejection before selecting another runner. Router IDs pass through as the model string; they do not require the upstream provider's own CLI. The router catalog records the reasoning levels each model accepts, per [Role values](#role-values).

Use the caller's effort override or the job's explicit table setting. If neither supplies effort, use the runner's documented model default. Do not introduce a separate personal effort policy.

A named role must not silently override the requested model or effort. Load its instructions into an ordinary delegate when the host's fixed role settings conflict. Set `fork_turns: "none"` when supported and pass a self-contained brief. Preserve further skill calls required by the upstream role; do not add a blanket leaf restriction.

Include the task, model, and effort in the agent name. With this tool's lowercase-letter, digit, and underscore constraint, use names such as `auth_scan_glm_5_3_flash_low`. In user-facing updates, use `auth_scan (GLM 5.3 Flash - low)`. When the runner exposes a free-form display name, use that readable form there too. Label inherited settings as inherited when their resolved values are unavailable. Report any fallback so the original label is not mistaken for the model that ran.

- Set `agent_type` to the definition selected by [Agent role](#agent-role) when the native tool supports it. Otherwise include that definition's instructions in the brief and omit `agent_type`.
- After collecting a completed or failed delegate's result, mark it done with the lifecycle tool available in the session. In Codex sessions exposing `interrupt_agent`, call it for the finished child. Use `close_agent` when that is the provided lifecycle tool.

## Ownership

- Each file has one writer, and each concurrent writer gets its own worktree.
- The calling skill determines whether the assignment is a leaf or may call other skills. The parent integrates every result.
- State the target branches, PRs, or services, any user-reserved boundaries, and whether the delegate or parent owns publication. The publication owner follows [Opening a PR](../ayvbrg-mode/playbooks/opening-a-pr.md). An edits-only or read-only delegate returns its result to the parent within that limit.
- Carry the requested task and its limits into the brief under [Never block on the human](../principle-never-block-on-the-human/SKILL.md). Execute assigned steps without new permission checkpoints. A leaf returns work outside its assignment to the parent while completing independent assigned work.

## Accept

Read the final reply, inspect the diff, and run the brief's verification commands yourself. The parent owns acceptance. A finished run and a confident final message are evidence, not acceptance.

For tracked assignments, complete [result acceptance](../ayvbrg-mode/references/progress-tracking.md#accept-results) before treating the assignment as complete or advancing its dependents.
