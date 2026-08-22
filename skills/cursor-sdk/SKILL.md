---
name: cursor-sdk
description: "Delegate one bounded coding task to a local Cursor SDK agent on the latest versioned Grok model at xhigh effort in fast mode."
disable-model-invocation: true
---

# Cursor SDK

Delegate through the [Cursor Python SDK](https://cursor.com/docs/sdk/python). The brief follows the Subagents section of `~/.agents/skills/ayvbrg-mode/SKILL.md`: goal, files, constraints, what done looks like, and the exact verification commands. Cursor loads that file itself through `~/.cursor/rules/agents.mdc`.

## Prerequisites

- `uv` is installed.
- `CURSOR_API_KEY` is set in the login shell. Check without printing it: `zsh -lic '[[ -n ${CURSOR_API_KEY:-} ]]'`.
- The account has SDK access and exposes a versioned Grok model with `xhigh` and `fast=true` parameters.

## Prepare

```bash
RUN_DIR=$(mktemp -d "${TMPDIR:-/tmp}/cursor-delegate.XXXXXX")
```

Write the brief to `$RUN_DIR/task.md` and this script to `$RUN_DIR/delegate.py` with the file-edit tool:

```python
import json
import os
import re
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

REQUESTED_MODEL = ""


def grok_version(model_id: str) -> tuple[int, ...] | None:
    match = re.fullmatch(r"grok-(\d+(?:\.\d+)*)", model_id)
    if match is None:
        return None
    return tuple(int(part) for part in match.group(1).split("."))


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
    if REQUESTED_MODEL:
        matches = [model for model in catalog if model.id == REQUESTED_MODEL]
        if len(matches) != 1:
            raise RuntimeError(f"Resolved model is absent from the live catalog: {REQUESTED_MODEL}")
        model = matches[0]
    else:
        grok_models = [model for model in catalog if grok_version(model.id) is not None]
        if not grok_models:
            available = ", ".join(
                model.id for model in catalog if "grok" in model.id.lower()
            )
            raise RuntimeError(
                f"No versioned Grok model is available. Grok entries: {available or 'none'}"
            )
        model = max(grok_models, key=lambda item: grok_version(item.id))
    effort = parameter_accepting(model, "xhigh", "effort")
    fast = next(
        (
            parameter
            for parameter in model.parameters
            if parameter.id == "fast"
            and "true" in {choice.value for choice in parameter.values}
        ),
        None,
    )
    if fast is None:
        raise RuntimeError(f"{model.id} does not expose fast=true for this account")

    selection = ModelSelection(
        id=model.id,
        params=[
            ModelParameterValue(id=effort.id, value="xhigh"),
            ModelParameterValue(id=fast.id, value="true"),
        ],
    )
    print(
        f"Delegating with {selection.id} ({effort.id}=xhigh, {fast.id}=true)",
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

The script discovers the account's live model catalog before starting the paid run. When the user names a model, resolve it with `cursor-agent --list-models` under the rule in `docs/agents/models.md` (written by `/setup-ayvbrg-stack`), then write that exact id into `REQUESTED_MODEL`. The SDK catalog verifies it again before launch. Without a request, the script selects the newest versioned Grok entry. It stops if the selected entry cannot satisfy the requested parameters, or if the completed run has no final reply. `SandboxOptions(enabled=False)` runs the agent with host-level authority, matching the other delegate skills.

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

Keep the process attached; when the harness backgrounds it, wait on that same process rather than starting a second one because output paused. Typed status, task, and tool-call events stay readable in `$RUN_DIR/stream.log`.

## Accept

Read `result.md`, inspect the diff, and run the brief's verification commands yourself. Delegation authorizes edits inside the named checkout; commits, pushes, and other external writes need the user's request.

## Boundaries

- Cursor's live model catalog is the source of truth for model IDs and parameters; do not hard-code a guessed Grok version.
- A local SDK agent reads, edits, and runs tools with the authority of its process, and the sandbox is off. Use a separate worktree.
- The SDK emits typed status, task, and tool-call messages through `run.messages()`. See the [stream-events documentation](https://cursor.com/docs/sdk/python#stream-events).
