---
name: delegate
description: "Delegate one bounded coding task to a named model. Spawns a current-harness subagent when the harness serves that model, and runs that model's CLI otherwise."
---

# Delegate

The caller names a role from `../ayvbrg-mode/references/delegates.md`, or a model with its parameters. The brief follows the Subagents section of `../ayvbrg-mode/SKILL.md`: goal, owned files, constraints, completion criteria, and the exact verification commands. Write it to a file and pass the path. A delegate starts with no parent context, so every fact it needs is in the brief or behind a file pointer.

## Choose the runner

1. **Native subagent.** Inspect the current harness's subagent tool. When it accepts the requested model, spawn the delegate there with the model and each parameter the tool exposes. Leave every other field at its default. The tool's own schema is the source of truth for which models it serves. The harness table below is the last known state.
2. **CLI runner.** When the harness cannot serve the model, read the reference for the registry row's runner and follow it in full. Each runner has host-level authority and no approval prompts. Keep its process attached, and when the harness backgrounds it, wait on that same process rather than starting a second one because output paused.
   - [`references/codex-cli.md`](references/codex-cli.md) for `gpt-5.6-*` and every codex-router model such as `opencode-go-responses/muse-spark-1.3-contributor`.
   - [`references/claude-code-cli.md`](references/claude-code-cli.md) for `claude-*` ids and their aliases.
   - [`references/cursor-sdk.md`](references/cursor-sdk.md) for `grok-*`.
3. **Fallback.** When the CLI, its login, or the model is unavailable before the run starts, spawn a current-harness subagent without a model override, keep the requested runner count, and say in the report that this delegate lacks its intended model. Report a delegate that fails after starting as a failed row.

| Harness     | Subagent tool                  | Serves natively                                                                        |
| ----------- | ------------------------------ | -------------------------------------------------------------------------------------- |
| Codex       | `spawn_agent`                  | `gpt-5.6-sol`, `gpt-5.6-luna`, and every model codex-router lists in its model picker |
| Claude Code | `Agent` with `model`           | aliases only: `fable` for `claude-fable-5-1`, plus `opus`, `sonnet`, `haiku`           |
| Cursor      | its subagent tool with a model | Cursor's model catalog, including `grok-4.6`                                           |

### Codex models

- `model` takes the exact catalog slug: `gpt-5.6-sol`, `gpt-5.6-luna`, `opencode-go/glm-5.3-flash`, `opencode-go-responses/muse-spark-1.3-contributor`. `reasoning_effort` takes the role's effort.
- Set `fork_turns` to `"none"` whenever `model` or `reasoning_effort` is set. A full-history fork inherits the parent's model and effort and rejects overrides.
- Each slug accepts its own effort levels. When the caller's effort is off the list, use the nearest level above it. Look the list up:

  ```bash
  jq -r '.models[] | select(.slug == "<slug>") | .supported_reasoning_levels[].effort' ~/.codex/codex-router/merged-models.json
  ```

- Omit `agent_type` unless the brief is for a named agent in `~/.codex/agents/`.
- Close each delegate with `close_agent` once its result is read. A finished agent holds a concurrency slot until closed.

## Ownership

- Each file has one writer, and each concurrent writer gets its own worktree.
- Delegates are leaves. Each one finishes its brief itself. The parent integrates every result and keeps approvals with the user.
- Delegation authorizes edits inside the named checkout. Commits, pushes, and other external writes need the user's request.

## Accept

Read the final reply, inspect the diff, and run the brief's verification commands yourself. The parent owns acceptance. A finished run and a confident final message are evidence, not acceptance.
