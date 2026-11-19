# Codex CLI runner

[Codex CLI](https://developers.openai.com/codex/cli/reference) runs `codex` rows and loads `~/.codex/AGENTS.md` itself.

**Check first:** `codex login status` succeeds, `jq` is installed, and the target is a Git working tree.

Codex CLI has no named-agent flag, so put the `developer_instructions` from `~/.codex/agents/ayvbrg-agent.toml` in the brief. Pass `-c service_tier="default"` on every launch, so the fast tier in `~/.codex/config.toml` never applies. `--dangerously-bypass-approvals-and-sandbox` runs with host authority and no prompts.

## Herdr TUI

```bash
herdr agent start <name> --kind codex --pane <id> -- \
	--dangerously-bypass-approvals-and-sandbox --search \
	-m <model> -c 'model_reasoning_effort="<effort>"' -c 'service_tier="default"'
```

## Rex TUI

```bash
codex --dangerously-bypass-approvals-and-sandbox --search \
	-m <model> -c 'model_reasoning_effort="<effort>"' -c 'service_tier="default"' "<prompt>"
```

## Non-interactive run

```bash
set -e -o pipefail
RUN_DIR=$(mktemp -d "${TMPDIR:-/tmp}/codex-delegate.XXXXXX")
cp "<brief-file>" "$RUN_DIR/task.md"
codex exec --dangerously-bypass-approvals-and-sandbox \
  --model "<model>" -c model_reasoning_effort='"<effort>"' -c service_tier='"default"' \
  --cd "<target>" --json --output-last-message "$RUN_DIR/result.md" \
  - < "$RUN_DIR/task.md" 2> "$RUN_DIR/stderr.log" | tee "$RUN_DIR/stream.log"
jq -ers 'map(select(.type == "thread.started") | .thread_id) | unique
  | if length == 1 then .[0] else error("missing or ambiguous thread ID") end' \
  "$RUN_DIR/stream.log" > "$RUN_DIR/conversation-id"
jq -es 'any(.[]; .type == "turn.completed") and all(.[]; .type != "turn.failed" and .type != "error")' \
  "$RUN_DIR/stream.log" > /dev/null
test -s "$RUN_DIR/result.md"
```

Accept `result.md` only after the process exits successfully with a completed turn. Record the thread UUID from `conversation-id`.

## Resume the assignment

`codex exec resume` has no `--cd`, so change directory first. Pass the recorded UUID, never `--last`, which can pick a parallel worker. Use a new run directory and the follow-up brief, then run the same checks and confirm the thread ID is unchanged.

```bash
(cd "<target>" && codex exec resume "<thread-uuid>" --dangerously-bypass-approvals-and-sandbox \
  --model "<model>" -c model_reasoning_effort='"<effort>"' -c service_tier='"default"' \
  --json --output-last-message "$RUN_DIR/result.md" \
  - < "$RUN_DIR/task.md" 2> "$RUN_DIR/stderr.log" | tee "$RUN_DIR/stream.log")
```

A failed resume may print an older reply. Its failed process leaves the follow-up incomplete.

Stored sessions live in `~/.codex/sessions/`. Read them only under the [transcript rule](../../../rules/transcripts.md).
