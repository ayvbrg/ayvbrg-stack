---
name: codex-cli
description: "Delegate one bounded coding task to Codex CLI with a durable progress stream, final reply, manifest, and native token record."
disable-model-invocation: true
---

# Codex CLI

Delegate through [Codex CLI](https://developers.openai.com/codex/cli/reference). Read `~/.agents/skills/DELEGATION.md` in full before launching it.

## Prerequisites

- `codex`, `jq`, and `tee` are installed.
- `codex login status` succeeds. OAuth is valid even when `OPENAI_API_KEY` is unset.
- The target is a Git working tree so the parent can distinguish and verify the delegate's edits.

## Prepare

Set the provider and absolute target, then create the shared run record:

```bash
DELEGATION_PROVIDER=codex
DELEGATION_TARGET=$(pwd -P)
DELEGATION_GLOBAL_AGENTS=$(realpath "$HOME/.codex/AGENTS.md")
```

Run the initialization block from the delegation contract. Write the complete handoff to `$DELEGATION_TASK_FILE` with the available file-edit tool.

## Run

`codex exec` reads the task from stdin, emits JSONL progress, writes the final reply separately, and exits when the turn finishes:

```bash
set -o pipefail
if codex exec \
  --sandbox workspace-write \
  --cd "$DELEGATION_TARGET" \
  --json \
  --output-last-message "$DELEGATION_RESULT_FILE" \
  - < "$DELEGATION_TASK_FILE" \
  2> "$DELEGATION_STDERR_FILE" \
  | tee -a "$DELEGATION_STREAM_FILE"; then
  DELEGATION_EXIT=0
else
  DELEGATION_EXIT=$?
fi

if ! jq -se '
  [.[] | select(.type == "turn.completed" and .usage != null)]
  | last
  | .usage
' "$DELEGATION_STREAM_FILE" > "$DELEGATION_USAGE_FILE"; then
  printf 'Codex returned no completed-turn usage.\n' >> "$DELEGATION_STDERR_FILE"
  DELEGATION_EXIT=1
fi
```

Run the provider-finalization block from the delegation contract. A successful provider run has a nonempty `result.md`, a native `usage.json`, and `manifest.json` status `awaiting_verification`.

Use `--model` only when the user chose a model. Keep the configured model otherwise. Use the same attached process for long tasks; `tee` makes progress inspectable at `$DELEGATION_STREAM_FILE` without a second UI or polling process.

## Accept

Read the result and usage, inspect the diff, and run the parent-acceptance block from the delegation contract with the task's exact gates. Report the completed run-record path together with Codex's native input, cached-input, and output token counts.

## Boundaries

- `--sandbox workspace-write` permits writes under the working root while keeping the Codex sandbox active.
- Use `--dangerously-bypass-approvals-and-sandbox` only when the entire delegate process is already contained by an external sandbox or disposable runner.
- `codex exec --help` is the local source of truth for installed flags. The [non-interactive mode documentation](https://developers.openai.com/codex/cli/reference#codex-exec) covers stdin, JSONL progress, sandboxing, and final-result capture.
