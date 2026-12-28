# t3-thread

`t3-thread` reads T3 Code threads from the command line. You can list threads, export one as Markdown or a notebook, or print a short handoff to start a new thread from.

It opens T3's SQLite database read-only, so it cannot change a thread.

## Install

`./install.sh` at the repository root installs every tool. To install only this one, run `uv tool install --editable .` here. To run it without installing:

```bash
uvx --from 'git+https://github.com/ayvbrg/ayvbrg-stack#subdirectory=tools/t3-thread' t3-thread list
```

## Use it

```bash
t3-thread list --project dashverse --limit 5
t3-thread export dc1a9fa3 -o thread.md
t3-thread brief dc1a9fa3
```

`export` and `brief` take a thread id or the start of one. If several threads match, the command prints their ids and stops.

| Command | Prints |
| --- | --- |
| `list` | The update time, provider, id, title, and project of recent threads, newest first. `--project` matches the start of a project id or part of its title. `--limit` defaults to 20. |
| `export THREAD` | Messages, tool calls, file changes, subagents, and todo lists in time order, with a heading for each run. `--format ipynb` writes a notebook with each shell command in a code cell. `--max-chars` cuts each tool input and output, 2,000 characters by default. |
| `brief THREAD` | The first request, the last three requests after it, open todo items, linked pull requests, subagents, touched files, recent commands, and the latest reply. It shortens the text to fit `--budget`, 2,000 tokens by default at four characters per token. |

`brief` does not call a model, so an unchanged thread always gives the same text.

The database is `~/.t3/userdata/statev2.sqlite`. Pass `--db PATH` before the command to read another one.

An export contains everything in the thread, including any secret pasted into it. Read it before you share it.

## Test

Run `uv run pytest` in this directory.
