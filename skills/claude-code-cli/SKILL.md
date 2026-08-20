---
name: claude-code-cli
description: "Delegate one bounded coding task to Claude Code with a durable progress stream, final reply, manifest, and native token and cost record."
disable-model-invocation: true
---

# Claude Code CLI

Delegate through [Claude Code](https://code.claude.com/docs/en/cli-reference). Read `~/.agents/skills/DELEGATION.md` in full before launching it.

## Prerequisites

- `claude`, `jq`, and `tee` are installed.
- `claude auth status` succeeds. OAuth and `claude setup-token` are valid even when `ANTHROPIC_API_KEY` is unset.
- The target is a trusted Git working tree. Print mode skips the workspace trust dialog.

## Prepare

Set the provider and absolute target, then create the shared run record:

```bash
DELEGATION_PROVIDER=claude
DELEGATION_TARGET=$(pwd -P)
DELEGATION_GLOBAL_AGENTS=$(realpath "$HOME/.codex/AGENTS.md")
```

Run the initialization block from the delegation contract. Write the complete handoff to `$DELEGATION_TASK_FILE` with the available file-edit tool.

## Run

Use print mode with streamed JSON so progress, tool activity, the final reply, and usage share one durable source:

```bash
set -o pipefail
if (
  cd "$DELEGATION_TARGET"
  claude -p "$(<"$DELEGATION_TASK_FILE")" \
    --permission-mode auto \
    --add-dir "$DELEGATION_POLICY_DIR" \
    --output-format stream-json \
    --verbose
) 2> "$DELEGATION_STDERR_FILE" \
  | tee -a "$DELEGATION_STREAM_FILE"; then
  DELEGATION_EXIT=0
else
  DELEGATION_EXIT=$?
fi

if ! jq -rse '
  [.[] | select(.type == "result")]
  | last
  | .result
  | select(type == "string" and length > 0)
' "$DELEGATION_STREAM_FILE" > "$DELEGATION_RESULT_FILE"; then
  printf 'Claude returned no final result event.\n' >> "$DELEGATION_STDERR_FILE"
  DELEGATION_EXIT=1
fi

if ! jq -se '
  [.[] | select(.type == "result" and .usage != null)]
  | last
  | {
      usage,
      model_usage: (.modelUsage // null),
      total_cost_usd: (.total_cost_usd // null),
      duration_ms: (.duration_ms // null),
      duration_api_ms: (.duration_api_ms // null),
      num_turns: (.num_turns // null)
    }
' "$DELEGATION_STREAM_FILE" > "$DELEGATION_USAGE_FILE"; then
  printf 'Claude returned no native usage object.\n' >> "$DELEGATION_STDERR_FILE"
  DELEGATION_EXIT=1
fi
```

Run the provider-finalization block from the delegation contract. A successful provider run has a nonempty `result.md`, a native `usage.json`, and `manifest.json` status `awaiting_verification`.

Add `--max-budget-usd <amount>` only when the orchestrator has a real spend limit from the user. Use `--model` or `--effort` only when the user chose them; otherwise keep the configured defaults. Use the same attached process for long tasks; `tee` makes progress inspectable at `$DELEGATION_STREAM_FILE`.

## Accept

Read the result and usage, inspect the diff, and run the parent-acceptance block from the delegation contract with the task's exact gates. Report the completed run-record path together with every native input, output, cache-read, cache-write, model-usage, and cost field Claude supplied.

## Boundaries

- `--permission-mode auto` lets Claude classify and run ordinary repository operations without disabling every permission check. `--add-dir "$DELEGATION_POLICY_DIR"` makes the authoritative global policy and its leaf skills readable.
- Use `--dangerously-skip-permissions` only when the entire delegate process is already contained by an external sandbox or disposable runner.
- `claude --help` is the local source of truth for installed flags. The [programmatic mode documentation](https://code.claude.com/docs/en/headless) covers streaming and result formats.
