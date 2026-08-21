---
name: opencode-cli
description: "Delegate one bounded coding task to OpenCode."
disable-model-invocation: true
---

# OpenCode CLI

Delegate through [OpenCode](https://opencode.ai/v2/docs/cli/). The brief follows the Subagents section of `~/.agents/AGENTS.md`: goal, files, constraints, what done looks like, and the exact verification commands. OpenCode loads that file itself through `~/.config/opencode/AGENTS.md`.

## Prerequisites

- `opencode2` and `jq` are installed, and `opencode2 auth list` reports at least one credential.
- The target is a Git working tree, with its own worktree for each concurrent writer.

## Run

Write the brief to a file, then run. `opencode2 run` takes it as the message and emits a JSONL event per step and tool call:

```bash
RUN_DIR=$(mktemp -d "${TMPDIR:-/tmp}/opencode-delegate.XXXXXX")
# write the brief to "$RUN_DIR/task.md" with the file-edit tool
(cd "<target>" && opencode2 run \
  --auto \
  --model 'openai/gpt-5.6-sol#high' \
  --format json \
  "$(<"$RUN_DIR/task.md")" \
  2> "$RUN_DIR/stderr.log" | tee "$RUN_DIR/stream.log")
```

The final reply is the text of the last step. Collect the parts that share the last `step_start`'s message ID so intermediate narration stays out of it:

```bash
jq -rs '
  ([.[] | select(.type == "step_start")] | last | .part.messageID) as $mid
  | [.[] | select(.type == "text" and .part.messageID == $mid) | .part.text]
  | join("\n\n")
' "$RUN_DIR/stream.log" > "$RUN_DIR/result.md"
```

`--model` is pinned so the delegate runs `openai/gpt-5.6-sol#high`; the variant joins the model reference after `#`. Resolve any model the user names through `opencode2 models` under the rule in `~/.agents/skills/MODELS.md`, then replace the pin with the resolved id. A user-named agent or variant still replaces its pin. Keep the process attached; when the harness backgrounds it, wait on that same process rather than starting a second one because output paused.

## Accept

Read `result.md`, inspect the diff, and run the brief's verification commands yourself. Delegation authorizes edits inside the named checkout; commits, pushes, and other external writes need the user's request.

## Boundaries

- `--auto` approves every permission OpenCode config has not denied, and this machine's config allows everything, so the delegate runs with host-level authority.
- A very large brief can exceed the shell argument limit; shorten it or write it into a file in the target the delegate reads first.
- `opencode2 run --help` is the local source of truth for installed flags. The [CLI documentation](https://opencode.ai/v2/docs/cli/) covers non-interactive runs, formats, and permission behavior.
