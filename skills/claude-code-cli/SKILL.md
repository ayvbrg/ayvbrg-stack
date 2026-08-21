---
name: claude-code-cli
description: "Delegate one bounded coding task to Claude Code."
disable-model-invocation: true
---

# Claude Code CLI

Delegate through [Claude Code](https://code.claude.com/docs/en/cli-reference). The brief follows the Subagents section of `~/.agents/AGENTS.md`: goal, files, constraints, what done looks like, and the exact verification commands. Claude Code loads that file itself through `~/.claude/CLAUDE.md`.

## Prerequisites

- `claude` and `jq` are installed, and `claude auth status` succeeds.
- The target is a trusted Git working tree, with its own worktree for each concurrent writer. Print mode skips the workspace trust dialog.

## Run

Write the brief to a file, then run in print mode with streamed JSON so progress and the final reply share one log:

```bash
RUN_DIR=$(mktemp -d "${TMPDIR:-/tmp}/claude-delegate.XXXXXX")
# write the brief to "$RUN_DIR/task.md" with the file-edit tool
(
  cd "<target>"
  claude -p "$(<"$RUN_DIR/task.md")" \
    --dangerously-skip-permissions \
    --model claude-opus-5 \
    --output-format stream-json \
    --verbose
) 2> "$RUN_DIR/stderr.log" | tee "$RUN_DIR/stream.log"
jq -rs '[.[] | select(.type == "result")] | last | .result' "$RUN_DIR/stream.log" > "$RUN_DIR/result.md"
```

`--model` is pinned to `claude-opus-5`. Resolve any model the user names through Claude Code's supported aliases under the rule in `~/.agents/skills/MODELS.md`, then replace the pin with the resolved value. Leave `--effort` unset so Claude Code's default applies unless the user chose one. Add `--max-budget-usd <amount>` only when the user set a spend limit. Keep the process attached; when the harness backgrounds it, wait on that same process rather than starting a second one because output paused.

## Accept

Read `result.md`, inspect the diff, and run the brief's verification commands yourself. Delegation authorizes edits inside the named checkout; commits, pushes, and other external writes need the user's request.

## Boundaries

- `--dangerously-skip-permissions` runs Claude with host-level authority and no permission prompts.
- `claude --help` is the local source of truth for installed flags. The [programmatic mode documentation](https://code.claude.com/docs/en/headless) covers streaming and result formats.
