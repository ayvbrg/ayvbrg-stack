# ayvbrg-tools

Command line tools for ayvbrg-stack. `ayws` manages a multi-repo workspace and its task worktrees. `desk` sees and drives desktop apps. `t3-thread` reads T3 Code threads. `net-loc` measures a branch's net lines of code. The runner hooks and `slop-check` live in [hooks](../../hooks/README.md).

## Install

[`install.sh`](../../install.sh) runs `uv tool install --editable` on this directory. Edits in the checkout take effect without a reinstall. To run a tool without installing it:

```bash
uvx --from 'git+https://github.com/ayvbrg/ayvbrg-stack#subdirectory=tools/ayvbrg-tools' t3-thread list
```

Run the tests from this directory with `uv run pytest`.

## ayws

```text
ayws sync
ayws add OWNER/NAME [--local] [--path P]
ayws new REPO... [--task T] [--base REF] [--branch B] [--existing-branch B] [--env P]... [--link P]...
ayws review PR_URL_OR_NUMBER [--repo REPO] [--task T] [--head SHA]
ayws status [TASK]
ayws audit [PATH...] [-b REF] [--transcripts DIR]
ayws rm [TASK [REPO...]] [--worktree PATH]... [--force] [--dry-run]
ayws env run --keys K1,K2 [--file F] -- CMD...
```

The workspace root is the nearest directory at or above the current one that holds `repos.txt`, or `--root DIR`. `repos.txt` (tracked) and `repos-local.txt` (gitignored) list one repo per line as `owner/name [path]`, with `#` comments. An anchor clone lives in `repos/<name>` unless the line gives a path. `repos.txt` lists team repos and `repos-local.txt` personal ones; `sync` treats both the same. Task work happens in `workspaces/<task>/<repo>` on branch `sess/<task>`. Every command except `env run` takes `--json`, prints plain text otherwise, and exits 1 with a one-line `error:` that names the fix. Each `--help` ends with examples.

| Command | Does |
| --- | --- |
| `sync` | Works like fastws `ws-sync`. It pulls the workspace repo first and stops if that fails, clones each listed repo that is missing, then runs `git pull` in parallel on each checkout whose current branch moved on GitHub (every checkout when `gh` cannot tell). It never resets, stashes, or discards: a failed pull is reported and left as it was. It warns when a checkout sits on a branch whose PR merged, adds checkouts under `repos/` that no list names to `repos-local.txt`, and never deletes one. When the root has `.githooks/`, it sets `core.hooksPath=.githooks` on the root repo. It exits 1 when any pull failed. |
| `add` | Appends the repo to `repos.txt`, or `repos-local.txt` with `--local`, then clones it. A second run is a no-op. It clones from `git@github.com:OWNER/NAME.git`; `AYWS_GIT_URL` overrides that with a template containing `{slug}`. |
| `new` | For each repo, requires a clean anchor on a branch that tracks `origin`, fetches, refuses an anchor that is ahead or diverged, and fast-forwards it. Then it creates `workspaces/TASK/REPO` on a new untracked branch `sess/TASK` from the anchor's upstream, or `--base`, `--branch`, or `--existing-branch` (`origin/B` creates a tracking branch). It symlinks the anchor's ignored, untracked `.env` and `.env.*` files, skipping example, sample, template, and dist names and anything under `node_modules` or `.venv`, plus an ignored `.claude/settings.local.json` and each `--link`. `--env` replaces the env discovery. It checks every destination before it links anything: an existing file, a symlinked parent directory, or a path the branch does not ignore stops the run. It never runs setup. A generated task name is `adjective-noun-HHMM`; pass it as `--task` to add sibling repos. A failure keeps any worktree it created and prints its path. |
| `review` | Reads the PR's head and base SHAs with `gh pr view`, fetches `refs/pull/N/head` into a temporary ref, checks that it still points at the head, makes sure the base commit is present, and creates a detached worktree at the head in `workspaces/<repo>-<N>-r<k>/<repo>`, with `k` the first free number. The anchor is not changed, so it may be dirty or detached. `--head SHA` fails when the PR head is no longer the SHA you recorded. A bare number needs `--repo` unless the current directory is inside that repo. |
| `status` | One row per task worktree: branch, uncommitted change count, commits ahead of and behind the upstream (or `origin/<branch>`), and the newest PR for the branch with its state from `gh pr list`. A merged PR's row names the `ayws rm` command that removes it. |
| `audit` | Read-only. For each listed anchor, or each PATH, it lists every linked worktree from `git worktree list`, wherever it lives, with size, age, whether HEAD is merged into the base, uncommitted work (`wip:N` tracked edits, `scratch:N` untracked files), remote state, PR state, the date of the newest transcript that names the worktree, and a suggested bucket: `hold-wip`, `hold-open-pr`, `review-history` (no transcript directory), `verify-recent-chat` (a transcript from the last 4 days), `safe` (merged or has a PR), or `review`. The base is `-b`, else `origin/HEAD`, then `origin/main`, then `origin/master`, fetched first. Transcripts come from `--transcripts` or `PSTACK_TRANSCRIPTS_DIR`. Rows sort by size. |
| `rm` | Removes the worktrees of TASK (or only its REPOs) and each `--worktree` path, then prunes and removes the empty task directory. It checks every target first and refuses a primary checkout, a path that is not a linked worktree, uncommitted changes, or commits on the branch that no remote has, unless `--force`. Detached worktrees are checked for changes only. Branches stay. `--dry-run` prints the plan. A second run is a no-op. |
| `env run` | Reads `KEY=VALUE` lines from the env file (default `.env` at the top of the current git worktree), adds only the `--keys` to the environment, and execs CMD. It never prints a value, and a missing key fails with its name. |

`--worktree` and `audit PATH` work outside a workspace, which the [worktree cleanup playbook](../../skills/ayvbrg-mode/playbooks/worktree-cleanup.md) relies on.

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

## desk

```bash
desk open TextEdit notes.txt --new
desk run -w 844:10725 "click --on 1" "type Hello" "key cmd+s"
desk capture -w 844:10725 --find Save
```

`desk` puts a small command line in front of [cua-driver](https://github.com/trycua/cua), which does the clicking, typing and screenshots. The driver must be installed and running, and on macOS it needs the Accessibility and Screen Recording permissions. `cua-driver doctor` checks both.

| Command | Does |
| --- | --- |
| `windows [APP]` | Lists windows, frontmost first, as `PID:ID`, app and title. |
| `open APP [FILE]...` | Starts the app in the background, waits for its window, and captures it. `--new` starts a separate instance. |
| `capture [APP]` | Prints the window as `window=PID:ID`, saves its image, and numbers its controls. An exact app name wins over a partial one. |
| `click`, `type`, `set`, `key`, `scroll`, `drag`, `menu`, `wait` | Act on the window `-w PID:ID`, then print what changed. `--on N` takes a row number and `--at X,Y` an image pixel. |
| `run ACTION...` | Runs several of those actions in order and stops at the first failure. It reads stdin, one action per line, when you pass none. |

Every action names its window, so agents can work in different windows at the same time. The latest snapshot of each window is kept in a temporary directory, and row numbers belong to it. `--json` prints the driver's result, and `--dry-run` prints the driver calls of an action without sending them. A failed action exits 1 with the driver's reason, and wrong usage exits 2.

## net-loc

```bash
net-loc            # against the merge base with origin/main, or main
net-loc v1.2.0
```

It prints the net change in code lines for each file between the base and `HEAD`, then the total. It leaves out tests, comments, Python docstrings, notebooks, Markdown and other docs, license files, and lock files.
