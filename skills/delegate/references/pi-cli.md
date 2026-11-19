# Pi runner

[Pi](https://pi.dev) runs `pi` rows. It routes OpenAI models through the hub in `~/.pi/agent/models.json` and loads `~/.agents/skills` and `~/.pi/agent/AGENTS.md`.

**Check first:** `pi auth check --provider openai` succeeds, `pi --list-models <id>` lists the model, and `jq` is installed. Run `./link-agent-skills.sh` if a linked file is missing.

| Row field | Pi argument |
| --- | --- |
| Model `openai/<id>` | `--model openai/<id>` |
| Effort | `--thinking <level>`, or omitted for `no effort override` |
| Any row | `PI_SERVICE_TIER=default` on every launch, so a saved fast tier never applies |

## Prepare the agent definition

Pi has no named-agent flag, so pass the Claude Code definition's body as a system prompt:

```bash
awk 'NR == 1 && /^---$/ { f = 1; next } f && /^---$/ { f = 0; next } !f' \
  "$HOME/.claude/agents/ayvbrg-agent.md" > "$RUN_DIR/agent.md"
test -s "$RUN_DIR/agent.md"
```

## Herdr TUI

```bash
herdr pane run <id> "export PI_SERVICE_TIER=default"
herdr agent start <name> --kind pi --pane <id> -- --model openai/<id> --thinking <effort> \
	--session-id <name> --append-system-prompt <run-dir>/agent.md
```

## Rex TUI

```bash
env PI_SERVICE_TIER=default pi --model openai/<id> --thinking <effort> \
	--session-id <name> --append-system-prompt <run-dir>/agent.md "<prompt>"
```

In either TUI, confirm the model, effort, and `tier: default` in the footer, and run `/tier default` if it shows another tier.

## Non-interactive run

Run from the target so Pi reads its `AGENTS.md`. Close stdin, because Pi waits on an open one.

```bash
set -e -o pipefail
RUN_DIR=$(mktemp -d "${TMPDIR:-/tmp}/pi-delegate.XXXXXX")
SESSION_ID="dlg-$(date +%Y%m%d%H%M%S)-$RANDOM"
cp "<brief-file>" "$RUN_DIR/task.md"
printf '%s\n' "$SESSION_ID" > "$RUN_DIR/session-id"
# write $RUN_DIR/agent.md as above
(cd "<target>" && PI_SERVICE_TIER=default pi --mode json \
  --model "openai/<id>" --thinking "<effort>" --session-id "$SESSION_ID" \
  --append-system-prompt "$RUN_DIR/agent.md" "@$RUN_DIR/task.md" \
  < /dev/null 2> "$RUN_DIR/stderr.log" | tee "$RUN_DIR/stream.log")
jq -ers '
  [.[] | select(.type == "agent_end" and .willRetry == false)] | last | .messages[-1]
  | if .role == "assistant" and .stopReason == "stop"
    then [.content[] | select(.type == "text") | .text] | join("")
    else error("failed terminal result: \(.stopReason // "none") \(.errorMessage // "")") end
' "$RUN_DIR/stream.log" > "$RUN_DIR/result.md"
test -s "$RUN_DIR/result.md"
```

An `agent_end` with `stopReason` `error` after Pi's three retries is a transport failure, not an assessment.

## Resume the assignment

Rerun the same command from the same target, with a new run directory, the follow-up brief as `task.md`, the earlier `agent.md`, and `SESSION_ID=$(cat <previous-run-dir>/session-id)`. A "no session matched" warning on a resume means Pi started a new conversation, so treat it as a [failed resume](failures.md).
