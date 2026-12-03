# ayvbrg-tools

Command line tools for ayvbrg-stack. `t3-thread` reads T3 Code threads. `net-loc` measures a branch's net lines of code. The runner hooks and `slop-check` live in [hooks](../../hooks/README.md).

## Install

[`install.sh`](../../install.sh) runs `uv tool install --editable` on this directory. Edits in the checkout take effect without a reinstall. To run a tool without installing it:

```bash
uvx --from 'git+https://github.com/ayvbrg/ayvbrg-stack#subdirectory=tools/ayvbrg-tools' t3-thread list
```

Run the tests from this directory with `uv run pytest`.

## t3-thread

```text
t3-thread [--db PATH] list [--project ID_PREFIX_OR_TITLE] [--limit N]
t3-thread [--db PATH] export THREAD [--format md|ipynb] [-o PATH] [--max-chars N]
t3-thread [--db PATH] brief THREAD [--budget TOKENS]
```

`THREAD` is a thread id or a unique prefix of one. The tool opens `~/.t3/userdata/statev2.sqlite` with `mode=ro`, so it cannot write to the store.

- `list` prints the update time, provider, id, title, and project of recent threads, newest first.
- `export` writes the thread's messages, tool calls, file changes, subagents, and todo lists in time order, under one heading per run. It cuts each tool input and output to `--max-chars`, default 2000. The notebook format puts each shell command in a code cell with its output.
- `brief` prints a handoff to paste into a new thread. It takes the goal from the first user message and adds the last three user requests, open todo items, linked pull requests, subagents, touched files, recent commands, and the latest assistant reply. It cuts the text until it fits the token budget, default 2000 tokens at four characters per token. It calls no model, so the same thread state gives the same brief.

## net-loc

```bash
net-loc            # against the merge base with origin/main, or main
net-loc v1.2.0
```

It prints the net change in code lines for each file between the base and `HEAD`, then the total. It leaves out tests, comments, Python docstrings, notebooks, Markdown and other docs, license files, and lock files.
