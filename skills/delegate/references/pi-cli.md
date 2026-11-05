# Pi runner

Run `pi` rows through [Pi](https://pi.dev). Pi routes OpenAI models through the CLIProxyAPI hub configured in `~/.pi/agent/models.json`. It loads the shared skills from `~/.agents/skills` and the global instructions from `~/.pi/agent/AGENTS.md`. Resolve the model and effort under [Role values](../SKILL.md#role-values) against the installed runner.

[Agent role](../SKILL.md#agent-role) selects the definition, defaulting to `ayvbrg-agent`. Pi has no named-agent flag. Strip the frontmatter from `~/.claude/agents/<agent-name>.md` and pass the body with `--append-system-prompt`. Preserve the caller's model and effort.

## Map the row

| Row field | Pi argument |
| --- | --- |
| Model `openai/<id>` | `--model openai/<id>` |
| Effort `<level>` | `--thinking <level>` |
| No effort override | Omit `--thinking` |
| Any row | `PI_SERVICE_TIER=fast` |

Run every Pi delegate on the fast tier, whatever the row says. Delegates on the default tier do not work through the service-tier extension. `PI_SERVICE_TIER=fast` is the per-process equivalent of `/tier fast`: set it on every launch so the run never depends on the tier saved by an interactive Pi session. When the model lacks the fast tier, Pi refuses the prompt and exits with an error rather than falling back to another tier. In T3 Code, which cannot pass the variable, follow [T3 Code delegation](t3-code.md#dispatch) to save the fast tier before dispatch.

## Prerequisites

- `pi` and `jq` are installed, and `pi auth check --provider openai` succeeds.
- `~/.pi/agent/models.json`, the service-tier extension, the requested `~/.claude/agents/<agent-name>.md`, and `~/.agents/skills` are installed. Run `./link-agent-skills.sh` from the active dotfiles checkout if any are missing.
- `pi --list-models <id>` lists the selected model under the `openai` provider.
- Give concurrent writers separate Git worktrees. A read-only assignment may share the target checkout.

## Prepare the agent definition

Write the definition body into the run directory before either launch:

```bash
DELEGATE_AGENT="ayvbrg-agent"
awk 'NR == 1 && /^---$/ { front = 1; next } front && /^---$/ { front = 0; next } !front' \
  "$HOME/.claude/agents/$DELEGATE_AGENT.md" > "$RUN_DIR/agent.md"
test -s "$RUN_DIR/agent.md"
```

## Herdr TUI

When [runner selection](../SKILL.md#choose-the-runner) chooses Herdr, follow the [shared Herdr procedure](herdr.md). Start the interactive CLI with the selected model, effort, tier, and agent definition:

```bash
herdr pane run <id> "export PI_SERVICE_TIER=fast"
herdr agent start <name> --kind pi --pane <id> -- \
	--model openai/<id> --thinking <effort> \
	--session-id <name> --append-system-prompt <run-dir>/agent.md
```

Confirm the model, effort, and `tier: fast` in the footer before sending the prompt. If the footer shows another tier, run `/tier fast` first. Then continue with the shared procedure's prompt, background wait, `result.md` read, acceptance, and pane cleanup.

## Rex TUI

When [runner selection](../SKILL.md#choose-the-runner) chooses Rex, follow the [shared Rex procedure](rex.md). Use this command after `--` in its `rex split`, followed by the prompt:

```bash
env PI_SERVICE_TIER=fast pi --model openai/<id> --thinking <effort> \
	--session-id <name> --append-system-prompt <run-dir>/agent.md "<prompt>"
```

Pi reports `working` and `done` through Rex program status, so the shared wait script applies unchanged. Confirm the model, effort, and `tier: fast` in the footer. If the footer shows another tier, run `/tier fast` before continuing. Then continue with the shared procedure's even layout, background wait, `result.md` read, acceptance, and pane cleanup.

## Non-interactive run

Launch through the parent's [CLI task tools](../SKILL.md#cli-tasks). Write the self-contained brief to a file before launch. Run from the assigned target so Pi reads that workspace's `AGENTS.md` and files. Pass a fresh session ID so a follow-up can resume this exact conversation:

```bash
set -e -o pipefail
RUN_DIR=$(mktemp -d "${TMPDIR:-/tmp}/pi-delegate.XXXXXX")
BRIEF_FILE="<brief-file>"
DELEGATE_AGENT="ayvbrg-agent"
DELEGATE_MODEL="openai/<id>"
DELEGATE_EFFORT="<effort>"
SESSION_ID="dlg-$(date +%Y%m%d%H%M%S)-$RANDOM"
cp "$BRIEF_FILE" "$RUN_DIR/task.md"
test -s "$RUN_DIR/task.md"
awk 'NR == 1 && /^---$/ { front = 1; next } front && /^---$/ { front = 0; next } !front' \
  "$HOME/.claude/agents/$DELEGATE_AGENT.md" > "$RUN_DIR/agent.md"
test -s "$RUN_DIR/agent.md"
printf '%s\n' "$SESSION_ID" > "$RUN_DIR/session-id"
(
  cd "<target>"
  PI_SERVICE_TIER=fast pi --mode json \
    --model "$DELEGATE_MODEL" \
    --thinking "$DELEGATE_EFFORT" \
    --session-id "$SESSION_ID" \
    --append-system-prompt "$RUN_DIR/agent.md" \
    "@$RUN_DIR/task.md" \
    < /dev/null \
    2> "$RUN_DIR/stderr.log" | tee "$RUN_DIR/stream.log"
)
jq -ers '
  [.[] | select(.type == "agent_end" and .willRetry == false)] | last
  | .messages[-1]
  | if .role == "assistant" and .stopReason == "stop"
    then [.content[] | select(.type == "text") | .text] | join("")
    else error("missing or failed terminal result: \(.stopReason // "none") \(.errorMessage // "")")
    end
' "$RUN_DIR/stream.log" > "$RUN_DIR/result.md"
test -s "$RUN_DIR/result.md"
```

Close stdin with `< /dev/null`. Pi waits on an open stdin before it starts the prompt. Keep the run directory for the session ID, stream, and stderr.

## Resume the assignment

Reopen the recorded session with the same model, effort, tier, and agent definition. Pass the follow-up brief as a new prompt, with a fresh result path:

```bash
RUN_DIR=$(mktemp -d "${TMPDIR:-/tmp}/pi-followup.XXXXXX")
SESSION_ID=$(cat "<previous-run-dir>/session-id")
cp "<previous-run-dir>/agent.md" "$RUN_DIR/agent.md"
cp "<follow-up-brief>" "$RUN_DIR/task.md"
(
  cd "<target>"
  PI_SERVICE_TIER=fast pi --mode json \
    --model "$DELEGATE_MODEL" --thinking "$DELEGATE_EFFORT" \
    --session-id "$SESSION_ID" --append-system-prompt "$RUN_DIR/agent.md" \
    "@$RUN_DIR/task.md" < /dev/null \
    2> "$RUN_DIR/stderr.log" | tee "$RUN_DIR/stream.log"
)
```

Extract the result with the same `jq` filter. Run the resume from the original target directory, since Pi stores sessions by project. A fresh run warns that no session matched its new ID. The same warning on a resume means Pi started a new conversation; treat that run as a failed resume under [Failure diagnosis](../SKILL.md#failure-diagnosis).

## Notes

- Pi retries a transient provider failure three times by default. An `agent_end` with `stopReason` `error` after those retries is a transport failure, not a completed assessment.
- `pi --help` is the local source of truth for installed flags. The installed package's `docs/json.md` describes the stream records.
- Sessions land in `~/.pi/agent/sessions/<project>/`, one JSONL file per session.
