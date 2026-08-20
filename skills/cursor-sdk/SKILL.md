---
name: cursor-sdk
description: "Delegate one bounded coding task to a local Cursor SDK agent using the latest available versioned Grok model with xhigh effort and fast mode, preserving progress, the final reply, a manifest, and native token usage."
disable-model-invocation: true
---

# Cursor SDK

Delegate through the [Cursor Python SDK](https://cursor.com/docs/sdk/python). Read `~/.agents/skills/DELEGATION.md` in full before launching it.

## Prerequisites

- `uv`, `jq`, and `tee` are installed.
- `CURSOR_API_KEY` is set in the login shell. Check without printing it: `zsh -lic '[[ -n ${CURSOR_API_KEY:-} ]]'`.
- The account has SDK access and exposes a versioned Grok model with `xhigh` and `fast=true` parameters.

## Prepare

Set the provider and absolute target, then create the shared run record:

```bash
DELEGATION_PROVIDER=cursor
DELEGATION_TARGET=$(pwd -P)
DELEGATION_GLOBAL_AGENTS=$(realpath "$HOME/.codex/AGENTS.md")
```

Run the initialization block from the delegation contract. Write the complete handoff to `$DELEGATION_TASK_FILE`, then set the temporary SDK script path:

```bash
CURSOR_SDK_SCRIPT="$DELEGATION_RUN_DIR/delegate.py"
```

Write this script to `$CURSOR_SDK_SCRIPT` with the available file-edit tool:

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
)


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


def usage_payload(usage) -> dict[str, int | None]:
    if usage is None:
        raise RuntimeError("Cursor returned no token usage for the completed run")
    return {
        "input_tokens": usage.input_tokens,
        "output_tokens": usage.output_tokens,
        "cache_read_tokens": usage.cache_read_tokens,
        "cache_write_tokens": usage.cache_write_tokens,
        "total_tokens": usage.total_tokens,
        "reasoning_tokens": usage.reasoning_tokens,
    }


def main() -> None:
    if len(sys.argv) != 5:
        raise SystemExit(
            "usage: delegate.py TARGET TASK_FILE RESULT_FILE USAGE_FILE"
        )

    target = os.path.abspath(sys.argv[1])
    prompt = Path(sys.argv[2]).read_text().strip()
    result_file = Path(sys.argv[3])
    usage_file = Path(sys.argv[4])
    if not prompt:
        raise RuntimeError("The delegation task file is empty")

    catalog = Cursor.models.list()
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
        local=LocalAgentOptions(cwd=target),
    ) as agent:
        run = agent.send(prompt)
        for message in run.messages():
            report(message)
        result = run.wait()

    final_reply = result.result.strip()
    if not final_reply:
        raise RuntimeError("Cursor returned an empty final reply")
    usage = usage_payload(result.usage)

    result_file.write_text(f"{final_reply}\n")
    usage_file.write_text(f"{json.dumps(usage, indent=2)}\n")
    print(final_reply, flush=True)
    print(f"Cursor run status: {result.status}", flush=True)
    print(f"[usage] {json.dumps(usage, sort_keys=True)}", flush=True)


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

The script discovers the account's live model catalog before starting the paid run. It stops if the newest versioned Grok entry cannot satisfy `xhigh` and `fast=true`, or if the completed run has no final reply or native token usage.

## Run

`--no-project` prevents `uv` from discovering or changing the target repository's Python environment. It also follows the global rule that Python runs through `uv`:

```bash
set -o pipefail
if zsh -lic 'exec "$@"' cursor-sdk \
  uv run --no-project --with cursor-sdk \
  "$CURSOR_SDK_SCRIPT" \
  "$DELEGATION_TARGET" \
  "$DELEGATION_TASK_FILE" \
  "$DELEGATION_RESULT_FILE" \
  "$DELEGATION_USAGE_FILE" \
  2> "$DELEGATION_STDERR_FILE" \
  | tee -a "$DELEGATION_STREAM_FILE"; then
  DELEGATION_EXIT=0
else
  DELEGATION_EXIT=$?
fi
```

The login shell loads `CURSOR_API_KEY` from the user's configured environment. Passing the command as positional arguments avoids interpolating task paths or secrets into shell source.

Run the provider-finalization block from the delegation contract. A successful provider run has a nonempty `result.md`, a native `usage.json`, and `manifest.json` status `awaiting_verification`. Use the same attached process for long tasks; typed status, task, and tool-call events remain inspectable at `$DELEGATION_STREAM_FILE`.

## Accept

Read the result and usage, inspect the diff, and run the parent-acceptance block from the delegation contract with the task's exact gates. Report the completed run-record path together with Cursor's native input, output, cache-read, cache-write, total, and reasoning token counts.

## Boundaries

- Cursor's live model catalog is the source of truth for model IDs and parameters; do not hard-code a guessed Grok version.
- A local SDK agent can read, edit, and run tools with the authority of its process. Use a separate worktree, and put the entire process in an external sandbox or disposable runner when unrestricted local command execution is unacceptable.
- The SDK emits typed status, task, and tool-call messages through `run.messages()`. See the [stream-events documentation](https://cursor.com/docs/sdk/python#stream-events).
