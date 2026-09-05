---
name: delegate
description: "Use when the user or an applicable workflow explicitly assigns a bounded task to a subagent, named model, or delegate role and needs the runner selected and its work accepted."
---

# Delegate

The caller names a role from [Delegate roles](../ayvbrg-mode/references/delegates.md), or a model with its parameters. Prepare the brief according to [Subagents](../ayvbrg-mode/SKILL.md#subagents). Include the goal, owned files, constraints, completion criteria, and exact verification commands. Include the authorized operations, their targets, and any user-reserved boundaries under [Ownership](#ownership). Write it to a file and pass the path. A delegate starts with no parent context, so every fact it needs is in the brief or behind a file pointer.

## Choose the runner

1. **Native subagent.** Inspect the current harness's subagent tool. When it accepts the requested model, spawn the delegate there with the model and supported parameters. For Codex, follow [Codex subagents](#codex-subagents), including the verified routed models. Leave unrelated fields at their defaults. A model's presence in the app picker alone does not establish native subagent support.
2. **CLI runner.** When the harness cannot serve the model, read the reference for the registry row's runner and follow it in full. Each runner has host-level authority and no approval prompts. Keep its process attached, and when the harness backgrounds it, wait on that same process rather than starting a second one because output paused.
   - [Codex CLI](references/codex-cli.md) for GPT models and enabled codex-router models when native spawning is unavailable.
   - [Claude Code CLI](references/claude-code-cli.md) for `claude-*` ids and their aliases.
   - [Cursor SDK](references/cursor-sdk.md) for `grok-*`.
3. **Fallback.** When the CLI, SDK, authentication method, or model is unavailable before the run starts, automatically spawn a current-harness subagent without a model override for that assignment. Preserve the requested runner count, brief, scope, and completion criteria. Report the requested model, the actual model and effort, and the reason for substitution. Label unresolved inherited settings as inherited. If no working subagent runner is available, report the unfilled assignment and blocker instead of reducing the required count. For a non-review assignment that fails after starting, report the failed row without replacing it.

For review assignments, preserve the required number of completed independent assessments. If a reviewer fails before completing its assessment, collect the failure, close the attempt, and dispatch a fresh substitute with the same frozen candidate and brief. Keep each review separate from implementation and from the other reviewers' findings. A completed review that finds defects counts as a completed assessment; its verdict is not a reason to replace it. Substitutes may use the same model family as another reviewer unless the workflow requires a particular family or fixed model for a controlled comparison. Disclose any reduced model diversity without claiming cross-family corroboration. If a working substitute that satisfies the assignment is unavailable, keep the review incomplete and continue independent work.

| Harness     | Subagent tool                  | Serves natively                                                                              |
| ----------- | ------------------------------ | -------------------------------------------------------------------------------------------- |
| Codex       | `spawn_agent`                  | Models advertised by the tool and the verified routes in [Codex subagents](#codex-subagents) |
| Claude Code | `Agent` with `model`           | aliases only: `fable` for `claude-fable-5-1`, plus `opus`, `sonnet`, `haiku`                 |
| Cursor      | its subagent tool with a model | Cursor's model catalog, including `grok-4.6`                                                 |

### Codex subagents

Use native subagents for bounded work within the current task. Creating a separate app task requires an explicit user request. Delegation still requires a user request or an applicable workflow instruction.

Use the exact model ID. The following codex-router routes have completed native subagent runs and may be tried even when omitted from the tool's advertised model list:

| Model                           | Supported reasoning levels |
| ------------------------------- | -------------------------- |
| `opencode-go/glm-5.3-flash`     | `low`, `high`, `max`       |
| `opencode-go/deepseek-v4-flash` | `low`, `high`, `max`       |

Exclude Muse Spark from model selection. Verify current reasoning support against the tool schema or the router's model metadata before spawning:

```bash
jq -r '.models[] | select(.slug == "<slug>") | .supported_reasoning_levels[].effort' ~/.codex/codex-router/merged-models.json
```

The parent selects `reasoning_effort` for each assignment unless the user specifies it. Choose from the model's supported levels:

- For `gpt-6-astra`, use `medium` for routine implementation, monitoring, and bounded checks. Use `high` for heavy reasoning, difficult implementation, synthesis, and code review. These are effort settings on the same model ID.
- For other models, use `low` for narrow, read-only scouts, `medium` where supported for routine implementation, and `high` for difficult work. Reserve higher levels for assignments that justify the added effort. For models without `medium`, choose `low` or `high` according to the task.

Respect fixed model and effort settings imposed by a named agent definition. Report an unsupported user-specified effort instead of silently changing it.

Always set `fork_turns: "none"`. Give each agent a self-contained brief with distinct ownership and instruct it to complete the assignment without further delegation.

Include the task, model, and effort in the agent name. With this tool's lowercase-letter, digit, and underscore constraint, use names such as `auth_scan_glm_5_3_flash_low`. In user-facing updates, use `auth_scan (GLM 5.3 Flash - low)`. When the runner exposes a free-form display name, use that readable form there too. Label inherited settings as inherited when their resolved values are unavailable. Report any fallback so the original label is not mistaken for the model that ran.

- Omit `agent_type` unless the brief is for a named agent in `~/.codex/agents/`.
- After collecting a completed or failed delegate's result, mark it done with the lifecycle tool available in the session. In Codex sessions exposing `interrupt_agent`, call it for the finished child. Use `close_agent` when that is the provided lifecycle tool.

## Ownership

- Each file has one writer, and each concurrent writer gets its own worktree.
- Delegates are leaves. Each one finishes its brief itself. The parent integrates every result.
- Follow [Repository delivery and authorization](../../rules/authorization.md). State the target branches, PRs, or services, any user-reserved boundaries, and whether the delegate or parent owns publication. The publication owner commits, pushes, and creates or updates the task's PR without another approval. Carry existing scoped authorization into the brief. An edits-only or read-only delegate returns its result to the parent within that limit.
- Carry out already-authorized operations without another confirmation. Delegation does not expand the grant. When an action exceeds it, return the exact target and action to the parent for resolution while completing independent authorized work.

## Accept

Read the final reply, inspect the diff, and run the brief's verification commands yourself. The parent owns acceptance. A finished run and a confident final message are evidence, not acceptance.
