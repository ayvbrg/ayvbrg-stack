# ayvbrg-hooks

This package has two commands. `ayvbrg-hook` answers the hooks of Claude Code, Codex, Antigravity, and Grok. `slop-check` scores prose for AI writing patterns.

This directory holds the program. The rules it applies, and the description of each hook, are in [`hooks/`](../../hooks/README.md).

## Install

`./install.sh` at the repository root installs every tool and registers the hooks. To do only that for this package, run these commands here:

```bash
uv tool install --editable '.[slop]'
ayvbrg-hook wire
```

The `slop` extra installs slopometer, which `slop-check` and the `slop` rule need.

## ayvbrg-hook

```text
ayvbrg-hook EVENT --harness claude|codex|agy|cursor
ayvbrg-hook wire [--check]
ayvbrg-hook rules [--format md|json] [-C DIR] [--check FILE | --write FILE]
```

- `EVENT` is `session-start`, `prompt`, `guard`, `style`, `air`, or `stop`. The command reads the runner's hook JSON on standard input and prints that runner's reply. `agy` is Antigravity, and `cursor` is Grok.
- `wire` registers the hooks in each runner's user config and keeps the other hooks there. `wire --check` changes nothing and exits 1 when a config is out of date.
- `rules` prints the rules that apply in a directory and exits 1 when one is invalid.

If a hook fails, it writes the error to standard error, exits 0, and lets the tool call through.

To see how your rules treat a call, save the call as JSON and send it to the hook. The command prints nothing when no rule matches.

```json
{"tool_name": "Bash", "tool_input": {"command": "git status"}, "cwd": "/path/to/project"}
```

```bash
ayvbrg-hook guard --harness claude < call.json
```

## slop-check

```bash
slop-check PR_BODY.md
gh pr view 12 --json body -q .body | slop-check -
uvx --from 'ayvbrg-hooks[slop] @ git+https://github.com/ayvbrg/ayvbrg-stack#subdirectory=tools/hooks' slop-check README.md
```

`slop-check` prints the score and each finding. It exits 1 when the worst finding reaches 12 or the density reaches 20. Text under 40 words is too short to score and exits 0. The first run on a machine downloads slopometer's 40 MB language model.

## Files

| File in `src/ayvbrg_hooks/` | Holds |
| --- | --- |
| `main.py` | The `ayvbrg-hook` command and the six events |
| `rules.py` | Reading and matching `rules.toml` |
| `wire.py` | Registering the hooks with each runner |
| `slop.py` | The `slop-check` command |

## Test

Run `uv run pytest` in this directory.
