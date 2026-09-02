---
name: omp-cli
description: "Delegate one bounded coding task to OMP."
---

# OMP CLI

Delegate through [Oh My Pi](https://github.com/can1357/oh-my-pi). The brief follows the Subagents section of `~/.agents/skills/ayvbrg-mode/SKILL.md`: goal, files, constraints, what done looks like, and the exact verification commands. OMP discovers the managed `~/.omp/agent/AGENTS.md` through its native provider and the shared `~/.agents/skills` through its agents provider.

## Prerequisites

- `omp` and `jq` are installed.
- The caller has configured and authenticated a provider that serves the requested model.
- The target is a Git working tree, with its own worktree for each concurrent writer.

## Run

Write the brief to a file, then run OMP in JSON print mode. Direct redirection preserves OMP's exit status. The parser runs only after a successful delegation:

```bash
RUN_DIR=$(mktemp -d "${TMPDIR:-/tmp}/omp-delegate.XXXXXX")
# write the brief to "$RUN_DIR/task.md" with the file-edit tool
DELEGATE_MODEL="<model>"
DELEGATE_EFFORT="<effort>"
omp -p \
  --mode json \
  --no-session \
  --auto-approve \
  --model "$DELEGATE_MODEL" \
  --thinking "$DELEGATE_EFFORT" \
  --cwd "<target>" \
  @"$RUN_DIR/task.md" \
  > "$RUN_DIR/stream.jsonl" \
  2> "$RUN_DIR/stderr.log" &&
jq -ers '
  [
    .[]
    | select(.type == "message_end" and .message.role == "assistant")
    | [.message.content[] | select(.type == "text") | .text]
    | join("\n")
  ]
  | last
  | select(length > 0)
' "$RUN_DIR/stream.jsonl" > "$RUN_DIR/result.md"
```

Set `DELEGATE_MODEL` and `DELEGATE_EFFORT` to the exact values supplied by the caller. Keep the process attached. When the harness backgrounds it, wait on that same process rather than starting a second one because output paused.

## Accept

Read `result.md`, inspect the diff, and run the brief's verification commands yourself. The parent owns acceptance. A successful OMP run and final message are evidence, not acceptance. Delegation authorizes edits inside the named checkout. Commits, pushes, and other external writes need the user's request.

## Boundaries

- `--auto-approve` gives OMP the host authority of its process without approval prompts. `--cwd` selects the working directory. It is not a filesystem or process sandbox.
- The brief is the task boundary. Give OMP one bounded task and a dedicated worktree when another writer runs concurrently.
- `omp --help` is the local source of truth for installed flags. The [Oh My Pi repository](https://github.com/can1357/oh-my-pi) documents the harness and provider setup.
