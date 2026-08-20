# Delegation contract

Read this before launching Claude Code, Codex, or Cursor as a delegated coding agent.

## Prepare the handoff

1. Read every applicable repository instruction and inspect `git status` before the delegate writes. Preserve pre-existing changes.
2. Give each concurrent writer a separate worktree. Multiple agents may read one checkout, but they must not write to it together.
3. Resolve the absolute path to the user's global `AGENTS.md`. Make it the delegate's authoritative global policy; do not copy its principles index into another document that can drift.
4. Write the full task to `task.md`. The delegate cannot see the parent conversation.

Use this shape:

```markdown
Read <absolute-path-to-global-AGENTS.md> and every applicable repository AGENTS.md before editing. Its Rigor section names the principles index and where to read it; when a condition fires, read the grouped index and then that leaf skill in full before acting. In your final reply, name only the principle that changed a decision and state what it changed.

Goal:
<one bounded outcome>

Context and evidence:
<relevant files, current behavior, and reproduction>

Constraints:
<scope, compatibility, pre-existing changes, and actions that are not authorized>

Done when:
<observable acceptance criteria and exact verification commands>

Implement the change, run the listed verification, and report the files changed and results.
```

The handoff is ready when the delegate can act without this conversation and completion is checkable from the working tree.

## Create the run record

Keep an append-only record under `${XDG_CACHE_HOME:-$HOME/.cache}/agent-delegation`. One directory belongs to one delegate run:

- `task.md`: the exact handoff.
- `stream.log`: raw streamed provider events or progress.
- `stderr.log`: diagnostics kept separate from the event stream.
- `result.md`: the delegate's final reply.
- `usage.json`: native token, cache, reasoning, and cost fields the provider returned.
- `verify.sh`: the exact parent acceptance commands.
- `verification.log`: the parent's independent acceptance commands and output.
- `manifest.json`: provider, target, status, timestamps, exit code, and artifact paths.

Set `DELEGATION_PROVIDER`, `DELEGATION_TARGET`, and `DELEGATION_GLOBAL_AGENTS` to the global policy's absolute path. Then run this initialization before writing `task.md`:

```bash
DELEGATION_ROOT="${XDG_CACHE_HOME:-$HOME/.cache}/agent-delegation"
DELEGATION_POLICY_DIR=$(dirname "$DELEGATION_GLOBAL_AGENTS")
mkdir -p "$DELEGATION_ROOT"
DELEGATION_RUN_DIR=$(mktemp -d "$DELEGATION_ROOT/${DELEGATION_PROVIDER}.XXXXXX")
DELEGATION_TASK_FILE="$DELEGATION_RUN_DIR/task.md"
DELEGATION_STREAM_FILE="$DELEGATION_RUN_DIR/stream.log"
DELEGATION_STDERR_FILE="$DELEGATION_RUN_DIR/stderr.log"
DELEGATION_RESULT_FILE="$DELEGATION_RUN_DIR/result.md"
DELEGATION_USAGE_FILE="$DELEGATION_RUN_DIR/usage.json"
DELEGATION_VERIFICATION_SCRIPT="$DELEGATION_RUN_DIR/verify.sh"
DELEGATION_VERIFICATION_FILE="$DELEGATION_RUN_DIR/verification.log"
DELEGATION_MANIFEST_FILE="$DELEGATION_RUN_DIR/manifest.json"
DELEGATION_STARTED_AT=$(date -u +%Y-%m-%dT%H:%M:%SZ)

touch \
  "$DELEGATION_TASK_FILE" \
  "$DELEGATION_STREAM_FILE" \
  "$DELEGATION_STDERR_FILE" \
  "$DELEGATION_VERIFICATION_FILE"
jq -n \
  --arg provider "$DELEGATION_PROVIDER" \
  --arg target "$DELEGATION_TARGET" \
  --arg global_agents "$DELEGATION_GLOBAL_AGENTS" \
  --arg started_at "$DELEGATION_STARTED_AT" \
  --arg task "$DELEGATION_TASK_FILE" \
  --arg stream "$DELEGATION_STREAM_FILE" \
  --arg stderr "$DELEGATION_STDERR_FILE" \
  --arg result "$DELEGATION_RESULT_FILE" \
  --arg usage "$DELEGATION_USAGE_FILE" \
  --arg verification_script "$DELEGATION_VERIFICATION_SCRIPT" \
  --arg verification "$DELEGATION_VERIFICATION_FILE" \
  '{
    provider: $provider,
    target: $target,
    global_agents: $global_agents,
    status: "running",
    started_at: $started_at,
    finished_at: null,
    exit_code: null,
    artifacts: {
      task: $task,
      stream: $stream,
      stderr: $stderr,
      result: $result,
      usage: $usage,
      verification_script: $verification_script,
      verification: $verification
    }
  }' > "$DELEGATION_MANIFEST_FILE"

printf 'Delegation record: %s\n' "$DELEGATION_RUN_DIR"
```

Stream stdout through `tee -a "$DELEGATION_STREAM_FILE"` so the user can follow it while the run is active. A log failure must not roll back or alter the delegate's working-tree changes; it makes the run record incomplete and prevents the parent from accepting the delegation as complete.

After the provider exits and its skill has written `result.md` and `usage.json`, set `DELEGATION_EXIT` to the provider command's exit status and finalize the manifest:

```bash
DELEGATION_STATUS=awaiting_verification
if (( DELEGATION_EXIT != 0 )) || [[ ! -s "$DELEGATION_RESULT_FILE" ]] || [[ ! -s "$DELEGATION_USAGE_FILE" ]]; then
  DELEGATION_STATUS=failed
  if (( DELEGATION_EXIT == 0 )); then
    DELEGATION_EXIT=1
  fi
fi

DELEGATION_FINISHED_AT=$(date -u +%Y-%m-%dT%H:%M:%SZ)
DELEGATION_MANIFEST_TMP=$(mktemp "$DELEGATION_RUN_DIR/manifest.XXXXXX")
jq \
  --arg status "$DELEGATION_STATUS" \
  --arg finished_at "$DELEGATION_FINISHED_AT" \
  --argjson exit_code "$DELEGATION_EXIT" \
  '.status = $status | .finished_at = $finished_at | .exit_code = $exit_code' \
  "$DELEGATION_MANIFEST_FILE" > "$DELEGATION_MANIFEST_TMP"
mv "$DELEGATION_MANIFEST_TMP" "$DELEGATION_MANIFEST_FILE"

test "$DELEGATION_STATUS" = awaiting_verification
```

The process exit or provider completion event proves the delegate stopped. If the orchestrator runs it asynchronously, keep its process handle and wait on that same process; do not start a duplicate because output pauses.

## Accept the result

Treat the delegate's report as a claim. Read `result.md`, inspect the resulting diff, and separate its edits from pre-existing changes. Write the exact acceptance commands from `task.md` to `$DELEGATION_VERIFICATION_SCRIPT` with the available file-edit tool:

```bash
#!/usr/bin/env bash
set -euo pipefail

<exact acceptance commands from task.md>
```

Make that script executable, run it from the target, and append its output to the record:

```bash
set -o pipefail
if (
  cd "$DELEGATION_TARGET"
  "$DELEGATION_VERIFICATION_SCRIPT"
) 2>&1 | tee -a "$DELEGATION_VERIFICATION_FILE"; then
  DELEGATION_VERIFICATION_EXIT=0
  DELEGATION_STATUS=completed
else
  DELEGATION_VERIFICATION_EXIT=$?
  DELEGATION_STATUS=failed
fi

DELEGATION_VERIFIED_AT=$(date -u +%Y-%m-%dT%H:%M:%SZ)
DELEGATION_MANIFEST_TMP=$(mktemp "$DELEGATION_RUN_DIR/manifest.XXXXXX")
jq \
  --arg status "$DELEGATION_STATUS" \
  --arg verified_at "$DELEGATION_VERIFIED_AT" \
  --argjson exit_code "$DELEGATION_VERIFICATION_EXIT" \
  '.status = $status | .verification = {
    status: $status,
    verified_at: $verified_at,
    exit_code: $exit_code
  }' \
  "$DELEGATION_MANIFEST_FILE" > "$DELEGATION_MANIFEST_TMP"
mv "$DELEGATION_MANIFEST_TMP" "$DELEGATION_MANIFEST_FILE"

test "$DELEGATION_STATUS" = completed
```

Read `usage.json` and report every native input, output, cache, reasoning, and cost field present. Never estimate a missing field. Report the run-record path so the user can inspect `stream.log` and the manifest.

Delegation authorizes work inside the stated checkout. It does not authorize commits, remote repository changes, deployments, or other external writes unless the user requested them.

Remove transient process handles after the child exits. Keep the completed run directory through handoff; delete only that exact directory when the user requests cleanup or no longer needs the record.

The delegation is complete only after the parent has verified the artifact and repository gate, captured native usage, and reported the durable record path.
