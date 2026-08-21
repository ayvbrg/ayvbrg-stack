---
name: codex-cli
description: "Delegate one bounded coding task to Codex CLI."
disable-model-invocation: true
---

# Codex CLI

Delegate through [Codex CLI](https://developers.openai.com/codex/cli/reference). The brief follows the Subagents section of `~/.agents/AGENTS.md`: goal, files, constraints, what done looks like, and the exact verification commands. Codex loads that file itself through `~/.codex/AGENTS.md`.

## Prerequisites

- `codex` is installed and `codex login status` succeeds.
- The target is a Git working tree, with its own worktree for each concurrent writer.

## Run

Write the brief to a file, then run. `codex exec` reads it from stdin, streams JSONL progress through `tee` so the run is readable while live, and writes the final reply on exit:

```bash
RUN_DIR=$(mktemp -d "${TMPDIR:-/tmp}/codex-delegate.XXXXXX")
# write the brief to "$RUN_DIR/task.md" with the file-edit tool
codex exec \
  --dangerously-bypass-approvals-and-sandbox \
  --model gpt-5.6-sol \
  -c model_reasoning_effort="high" \
  --cd "<target>" \
  --json \
  --output-last-message "$RUN_DIR/result.md" \
  - < "$RUN_DIR/task.md" \
  2> "$RUN_DIR/stderr.log" | tee "$RUN_DIR/stream.log"
```

`--model` and `model_reasoning_effort` are pinned so the delegate runs `gpt-5.6-sol` at `high` whatever `~/.codex/config.toml` sets. Resolve any model the user names through `codex debug models` under the rule in `~/.agents/skills/MODELS.md`, then replace the pin with the resolved id. Keep the process attached; when the harness backgrounds it, wait on that same process rather than starting a second one because output paused.

## Accept

Read `result.md`, inspect the diff, and run the brief's verification commands yourself. Delegation authorizes edits inside the named checkout; commits, pushes, and other external writes need the user's request.

## Boundaries

- `--dangerously-bypass-approvals-and-sandbox` runs Codex with host-level authority and no approval prompts.
- `codex exec --help` is the local source of truth for installed flags. The [non-interactive mode documentation](https://developers.openai.com/codex/cli/reference#codex-exec) covers stdin, JSONL progress, and final-result capture.
