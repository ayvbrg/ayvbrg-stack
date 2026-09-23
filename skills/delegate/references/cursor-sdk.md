# Cursor SDK runner

Run through the [Cursor Python SDK](https://cursor.com/docs/sdk/python). Include the required instruction and skill paths in the delegate brief; this catalog is installed for Codex and Claude Code, not Cursor.

## Prerequisites

- `uv` is installed.
- `CURSOR_API_KEY` is set in the login shell. Check without printing it: `zsh -lic '[[ -n ${CURSOR_API_KEY:-} ]]'`.
- The account has SDK access and exposes the requested model and parameters.

## Prepare

```bash
RUN_DIR=$(mktemp -d "${TMPDIR:-/tmp}/cursor-delegate.XXXXXX")
```

Write the brief to `$RUN_DIR/task.md` and this script to `$RUN_DIR/delegate.py` with the file-edit tool:

```python
import json
import os
import sys
import traceback
from pathlib import Path

from cursor_sdk import (
    Agent,
    Cursor,
    LocalAgentOptions,
    ModelParameterValue,
    ModelSelection,
    SandboxOptions,
)

REQUESTED_MODEL = "<model>"
REQUESTED_EFFORT = "<effort>"
REQUESTED_FAST = "<fast>"


def parameter_accepting(model, value: str, name: str):
    matches = [
        parameter
        for parameter in model.parameters
        if value in {choice.value for choice in parameter.values}
    ]
    if len(matches) != 1:
        raise RuntimeError(
            f'{model.id} does not expose one unambiguous {name} parameter for "{value}"'
        )
    return matches[0]


def compact(value, limit: int) -> str:
    if value is None:
        return ""
    try:
        rendered = json.dumps(value, default=str, sort_keys=True)
    except TypeError:
        rendered = str(value)
    rendered = " ".join(rendered.split())
    if len(rendered) <= limit:
        return rendered
    return f"{rendered[:limit]}…"


def report(message) -> None:
    message_type = getattr(message, "type", "")
    if message_type == "status":
        print(f"[status] {message.status}: {message.message}", flush=True)
    elif message_type == "task":
        print(f"[task] {message.status}: {message.text}", flush=True)
    elif message_type == "tool_call":
        detail = message.args if message.status == "running" else message.result
        suffix = compact(detail, 800)
        if suffix:
            suffix = f" {suffix}"
        print(f"[tool] {message.status}: {message.name}{suffix}", flush=True)


def main() -> None:
    if len(sys.argv) != 4:
        raise SystemExit("usage: delegate.py TARGET TASK_FILE RESULT_FILE")

    target = os.path.abspath(sys.argv[1])
    prompt = Path(sys.argv[2]).read_text().strip()
    result_file = Path(sys.argv[3])
    if not prompt:
        raise RuntimeError("The delegation task file is empty")

    catalog = Cursor.models.list()
    matches = [model for model in catalog if model.id == REQUESTED_MODEL]
    if len(matches) != 1:
        raise RuntimeError(f"Resolved model is absent from the live catalog: {REQUESTED_MODEL}")
    model = matches[0]
    effort = parameter_accepting(model, REQUESTED_EFFORT, "effort")
    fast = next(
        (
            parameter
            for parameter in model.parameters
            if parameter.id == "fast"
            and REQUESTED_FAST in {choice.value for choice in parameter.values}
        ),
        None,
    )
    if fast is None:
        raise RuntimeError(
            f"{model.id} does not expose fast={REQUESTED_FAST} for this account"
        )

    selection = ModelSelection(
        id=model.id,
        params=[
            ModelParameterValue(id=effort.id, value=REQUESTED_EFFORT),
            ModelParameterValue(id=fast.id, value=REQUESTED_FAST),
        ],
    )
    print(
        f"Delegating with {selection.id} "
        f"({effort.id}={REQUESTED_EFFORT}, {fast.id}={REQUESTED_FAST})",
        flush=True,
    )

    with Agent.create(
        model=selection,
        local=LocalAgentOptions(
            cwd=target,
            sandbox_options=SandboxOptions(enabled=False),
            auto_review=False,
        ),
    ) as agent:
        run = agent.send(prompt)
        for message in run.messages():
            report(message)
        result = run.wait()

    final_reply = result.result.strip()
    if not final_reply:
        raise RuntimeError("Cursor returned an empty final reply")

    result_file.write_text(f"{final_reply}\n")
    print(final_reply, flush=True)
    print(f"Cursor run status: {result.status}", flush=True)


exit_code = 0
try:
    main()
except Exception:
    traceback.print_exc()
    exit_code = 1
finally:
    print("[cursor-sdk finished]", flush=True)

raise SystemExit(exit_code)
```

Replace the three placeholders with the model, effort, and fast values supplied by the caller. The SDK catalog verifies them before launch. Once launched, a run with no final reply fails without a second dispatch. `SandboxOptions(enabled=False)` runs the agent with host-level authority, matching the other runners.

## Run

`--no-project` prevents `uv` from discovering or changing the target repository's Python environment. It also follows the global rule that Python runs through `uv`:

```bash
zsh -lic 'exec "$@"' cursor-sdk \
  uv run --no-project --with cursor-sdk \
  "$RUN_DIR/delegate.py" \
  "<target>" \
  "$RUN_DIR/task.md" \
  "$RUN_DIR/result.md" \
  2> "$RUN_DIR/stderr.log" | tee "$RUN_DIR/stream.log"
```

The login shell loads `CURSOR_API_KEY` from the user's configured environment. Passing the command as positional arguments avoids interpolating task paths or secrets into shell source.

Typed status, task, and tool-call events stay readable in `$RUN_DIR/stream.log`. Read `result.md` for the final reply.

## Boundaries

- Cursor's live model catalog verifies the requested model ID and parameters before the paid run.
- A local SDK agent reads, edits, and runs tools with the authority of its process, and the sandbox is off. Use a separate worktree.
- The SDK emits typed status, task, and tool-call messages through `run.messages()`. See the [stream-events documentation](https://cursor.com/docs/sdk/python#stream-events).
