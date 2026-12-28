# ayws

`ayws` keeps the repositories of a multi-repo workspace current, and creates, inspects, and removes the Git worktrees you do task work in.

## Install

`./install.sh` at the repository root installs every tool. To install only this one, run `uv tool install --editable .` here. To run it without installing:

```bash
uvx --from 'git+https://github.com/ayvbrg/ayvbrg-stack#subdirectory=tools/ayws' ayws --help
```

## Start a task

```bash
ayws sync
ayws new studio-chat frameo-pro --task login-fix
ayws status login-fix
ayws rm login-fix
```

`sync` clones and pulls the listed repositories. `new` creates `workspaces/login-fix/studio-chat` and `workspaces/login-fix/frameo-pro`, each on the branch `sess/login-fix`. `rm` removes both worktrees after you push the work and keeps the branches.

## Workspace layout

The workspace root is the nearest directory, at or above the current one, that holds `repos.txt`. Pass `--root DIR` to name another.

| Path | Holds |
| --- | --- |
| `repos.txt` | Team repositories, tracked in Git. Each line is `owner/name [path]`, and `#` starts a comment. |
| `repos-local.txt` | Your own repositories in the same format, ignored by Git |
| `repos/<name>` | The anchor: the primary clone of a repository, unless its line gives another path |
| `workspaces/<task>/<repo>` | One worktree for one task |

## Commands

Every command except `env run` accepts `--json`. An error prints one `error:` line with the fix and exits 1. `ayws COMMAND --help` lists the options and examples.

### `sync`

`sync` pulls the workspace repository first and stops if that pull fails. It then clones each listed repository that is missing and runs `git pull` in the others, 8 at a time. It skips a checkout whose current branch has not moved on GitHub. When `gh` cannot answer, it pulls every checkout.

- `sync` never resets, stashes, or discards changes. It reports a failed pull, leaves that checkout as it was, and exits 1.
- It warns when the current branch of a checkout has a merged pull request.
- It adds each unlisted clone under `repos/` to `repos-local.txt`.
- When the root has a `.githooks/` directory, it sets `core.hooksPath=.githooks` on the root repository.

### `add OWNER/NAME [--local] [--path P]`

`add` lists the repository in `repos.txt`, or in `repos-local.txt` with `--local`, and clones it. A second run changes nothing. It clones from `git@github.com:OWNER/NAME.git`. For another host, set `AYWS_GIT_URL` to a URL that contains `{slug}`.

### `new REPO... [--task T]`

`new` fast-forwards each anchor to its upstream branch and creates the worktrees from there. The anchor must be clean, on a branch that tracks `origin`, and not ahead of it. The workspace root is the exception. `new` only fetches it, so the root can have local changes.

| Option | Effect |
| --- | --- |
| `--task T` | Names the task. Reuse a name to add repositories to that task. The default is a generated `adjective-noun-HHMM`. |
| `--base REF` | Starts the branch at `REF` |
| `--branch B` | Names the new branch |
| `--existing-branch B` | Checks out a local branch, or tracks a remote one given as `origin/B` |
| `--env PATH` | Links only this env file. Repeatable. |
| `--link PATH` | Also links this ignored file. Repeatable. |

By default `new` symlinks the anchor's ignored `.env` and `.env.*` files and its ignored `.claude/settings.local.json`. It skips example, sample, template, and dist files, and anything under `node_modules` or `.venv`. It stops before it links anything if a destination exists, is not ignored on the new branch, or sits behind a symlinked directory.

`new` does not install dependencies. After a failure it keeps the worktrees it created and prints their paths.

### `review PR [--repo REPO] [--task T] [--head SHA]`

`review` creates a detached worktree at the head commit of a pull request, in `workspaces/<repo>-<N>-r<k>/<repo>`. `PR` is a URL, or a number with `--repo` or from inside that repository. The anchor does not change, so it can have local changes. With `--head SHA`, `review` fails if the pull request has moved to another commit.

### `status [TASK]`

`status` prints one row per task worktree: the branch, the number of uncommitted changes, the commits ahead of and behind the upstream, and the newest pull request for the branch. A row with a merged pull request includes the `ayws rm` command that removes it.

### `audit [PATH...] [--base REF] [--transcripts DIR]`

`audit` lists every linked worktree of the listed anchors, or of each `PATH`, with the largest first. It never deletes anything. Each row suggests a bucket:

| Bucket | Meaning |
| --- | --- |
| `hold-wip` | Tracked files have uncommitted edits |
| `hold-open-pr` | The branch has an open pull request |
| `review-history` | No transcript directory was given, so nobody has checked for recent sessions |
| `verify-recent-chat` | A transcript from the last 4 days names the worktree |
| `safe` | The commit is merged into the base, or the branch has a closed or merged pull request |
| `review` | None of the above |

The base is `--base`, or the first of `origin/HEAD`, `origin/main`, and `origin/master` that exists. The transcript directory is `--transcripts` or `PSTACK_TRANSCRIPTS_DIR`.

### `rm [TASK [REPO...]] [--worktree PATH] [--force] [--dry-run]`

`rm` removes the worktrees of a task, or only the named repositories in it, and then the empty task directory. `--worktree PATH` removes a linked worktree of any repository.

`rm` checks every target before it removes the first one. It refuses a worktree with uncommitted changes, or with commits on its branch that no remote has. `--force` removes those worktrees and loses the uncommitted changes. `rm` never removes a primary clone or a branch. `--dry-run` prints the plan.

### `env run --keys K1,K2 [--file F] -- CMD...`

`env run` reads the named keys from an env file, adds them to the environment, and runs `CMD`. The default file is `.env` at the top of the current worktree. It never prints a value. When a key is missing, it fails with the key's name.

```bash
ayws env run --keys DATABASE_URL -- psql -c "select 1"
```

`audit PATH`, `rm --worktree`, and `env run` also work outside a workspace.

## Test

Run `uv run pytest` in this directory.
