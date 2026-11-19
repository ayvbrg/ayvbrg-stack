# Claude Code CLI runner

[Claude Code's CLI](https://code.claude.com/docs/en/cli-reference) runs `claude-code` rows and loads the linked skills and `~/.claude/CLAUDE.md`. `--agent ayvbrg-agent` loads the definition without fixing a model or effort.

**Check first:** `claude auth status` succeeds, `jq` is installed, and `~/.claude/agents/ayvbrg-agent.md` exists.

`thinking adaptive` is the model's native adaptive thinking at the `--effort` level, with no separate flag. If the configuration disables it, report that rather than claiming it ran. Never add `--fallback-model`, because Delegate owns substitutions.

## Herdr TUI

```bash
herdr agent start <name> --kind claude --pane <id> -- \
	--agent ayvbrg-agent --model <model> --effort <effort> --dangerously-skip-permissions
```

## Rex TUI

```bash
claude --agent ayvbrg-agent --model <model> --effort <effort> --dangerously-skip-permissions "<prompt>"
```

## Non-interactive run

Run from the target so Claude reads its `CLAUDE.md`.

```bash
set -e -o pipefail
RUN_DIR=$(mktemp -d "${TMPDIR:-/tmp}/claude-delegate.XXXXXX")
cp "<brief-file>" "$RUN_DIR/task.md"
(cd "<target>" && claude -p --agent ayvbrg-agent --model "<model>" --effort "<effort>" \
  --permission-mode bypassPermissions --output-format stream-json --verbose \
  < "$RUN_DIR/task.md" 2> "$RUN_DIR/stderr.log" | tee "$RUN_DIR/stream.log")
jq -ers 'map(select(.type == "result")) | if length == 1 and (.[0] | .subtype == "success" and .is_error == false and (.result | length > 0))
  then .[0].result else error("missing or failed terminal result") end' \
  "$RUN_DIR/stream.log" > "$RUN_DIR/result.md"
jq -ers 'map(select(.type == "system" and .subtype == "init") | .session_id) | unique
  | if length == 1 then .[0] else error("missing or ambiguous conversation ID") end' \
  "$RUN_DIR/stream.log" > "$RUN_DIR/conversation-id"
```

An exit failure or an empty result leaves the assignment unfilled. Record the conversation UUID from `conversation-id`.

## Resume the assignment

Rerun the same command with `--resume "<conversation-uuid>"` after `-p`, a new run directory, and the follow-up brief, then confirm the conversation ID is unchanged. Never use `--continue`, which can pick another worker's conversation. The resumed conversation keeps its old instructions, so put amendments and the write boundary in the follow-up brief.

Read stored sessions only under the [transcript rule](../../../rules/transcripts.md).
