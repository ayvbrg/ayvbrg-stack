# Antigravity CLI runner

The `agy` CLI runs `antigravity` rows outside T3 Code and loads `~/.gemini/config/skills` and `~/.gemini/config/AGENTS.md`. Inside T3 Code, use `delegate_task` with `providerInstanceId: "antigravity"`, `model: "<model>"`, and `options: { thought_level: "<effort>" }`.

**Check first:** `agy models` lists `<model>-<effort>` (or `<model>`), and `~/.gemini/config/skills` is linked. Run `./link-agent-skills.sh` if a linked file is missing.

| Row field | `agy` argument |
| --- | --- |
| Model `<id>` | `--model <id>` (or `--model <id>-<effort>` if `agy models` lists effort-suffixed IDs) |
| Effort | `--effort <level>`, or omitted for `no effort override` |

## Rex TUI

```bash
agy --model "<model>" --effort "<effort>" --dangerously-skip-permissions -i "<prompt>"
```

## Non-interactive run

Run from the target so Antigravity discovers workspace `AGENTS.md` and `.agents/` customizations.

```bash
set -e -o pipefail
RUN_DIR=$(mktemp -d "${TMPDIR:-/tmp}/agy-delegate.XXXXXX")
cp "<brief-file>" "$RUN_DIR/task.md"
(cd "<target>" && agy -p --model "<model>" --effort "<effort>" \
  --dangerously-skip-permissions --output-format text \
  < "$RUN_DIR/task.md" > "$RUN_DIR/result.md" 2> "$RUN_DIR/stderr.log")
test -s "$RUN_DIR/result.md"
```

Include the `ayvbrg-agent` instructions in the brief, since `agy` has no separate `ayvbrg-agent` definition file. An exit failure or an empty `result.md` leaves the assignment unfilled.

## Resume the assignment

Rerun the same command with `--conversation "<conversation-id>"` after `-p`, a new run directory, and the follow-up brief. Never use `--continue`, which can pick another worker's conversation.
