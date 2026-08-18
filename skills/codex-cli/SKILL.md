---
name: codex-cli
description: "Delegate a coding task to OpenAI Codex CLI. Use when building a feature, refactoring, reviewing a PR, or fixing a batch of issues with Codex."
disable-model-invocation: true
---

# Codex CLI

Delegate coding tasks to [Codex](https://github.com/openai/codex), OpenAI's autonomous coding agent CLI.

## When to use

- Building features
- Refactoring
- PR reviews
- Batch issue fixing

## Prerequisites

- Codex installed: `npm install -g @openai/codex`
- OpenAI auth configured: either `OPENAI_API_KEY` or Codex OAuth credentials from the Codex CLI login flow. A valid OAuth session lives under `~/.codex/auth.json` — a missing `OPENAI_API_KEY` alone is not proof that auth is missing.
- **Must run inside a git repository** — Codex refuses to run outside one

## One-shot tasks

```bash
cd ~/project && codex exec 'Add dark mode toggle to settings'
```

For scratch work (Codex needs a git repo):

```bash
cd $(mktemp -d) && git init && codex exec 'Build a snake game in Python'
```

## Long tasks

`codex exec` runs to completion and exits. For anything long enough that you want to watch it, give it its own terminal.

### Inside herdr (`HERDR_ENV=1`)

Run it in a sibling pane so you can read progress and answer prompts. See the `herdr` skill for the full pane API.

```bash
PANE=$(herdr pane split --current --direction right --no-focus --cwd ~/project \
  | python3 -c 'import sys,json; print(json.load(sys.stdin)["result"]["pane"]["pane_id"])')
herdr pane run "$PANE" "codex exec --sandbox workspace-write 'Refactor the auth module'"

# read progress
herdr pane read "$PANE" --source recent --lines 60

# answer a question Codex asks
herdr pane run "$PANE" "yes"

# stop it
herdr pane close "$PANE"
```

### Outside herdr

```bash
cd ~/project && codex exec --sandbox workspace-write 'Refactor the auth module' > /tmp/codex-auth.log 2>&1 &
tail -f /tmp/codex-auth.log
```

## Key flags

| Flag                                         | Effect                                                                                      |
| -------------------------------------------- | ------------------------------------------------------------------------------------------- |
| `exec "prompt"`                              | One-shot execution, exits when done                                                         |
| `--sandbox workspace-write` (`-s`)           | Sandboxed but auto-approves file changes in the workspace (the recommended auto-build mode) |
| `--dangerously-bypass-approvals-and-sandbox` | No sandbox, no approvals (fastest, most dangerous; `--yolo` still works as a hidden alias)  |
| `--sandbox danger-full-access`               | No Codex sandbox; useful when the host context breaks bubblewrap                            |

> **Deprecated:** `--full-auto` still works but the live CLI warns to use `--sandbox workspace-write` instead.

## Sandbox failures in service contexts

When Codex runs from a daemon or service context rather than an interactive shell, `workspace-write` sandboxing can fail even though the same command works in your terminal. Typical symptoms are bubblewrap/user-namespace errors: `setting up uid map: Permission denied`, `loopback: Failed RTM_NEWADDR: Operation not permitted`.

There, prefer:

```bash
codex exec --sandbox danger-full-access "<task>"
```

Use process boundaries as the safety layer instead: an explicit working directory, clean git status before launch, narrow task prompts, `git diff` review, targeted tests, and confirmation before committing broad changes.

## PR reviews

Clone to a temp directory for safe review:

```bash
REVIEW=$(mktemp -d) && git clone https://github.com/user/repo.git $REVIEW && cd $REVIEW \
  && gh pr checkout 42 && codex review --base origin/main
```

## Parallel issue fixing with worktrees

Create a worktree per issue, then run Codex in each.

```bash
cd ~/project
git worktree add -b fix/issue-78 /tmp/issue-78 main
git worktree add -b fix/issue-99 /tmp/issue-99 main
```

Inside herdr, give each its own tab so you can watch them side by side:

```bash
PANE=$(herdr tab create --cwd /tmp/issue-78 --label "codex: issue-78" --no-focus \
  | python3 -c 'import sys,json; print(json.load(sys.stdin)["result"]["root_pane"]["pane_id"])')
herdr pane run "$PANE" "codex --sandbox workspace-write exec 'Fix issue #78: <description>. Commit when done.'"
```

Outside herdr, background each with its own log:

```bash
(cd /tmp/issue-78 && codex --sandbox workspace-write exec 'Fix issue #78: <description>. Commit when done.') > /tmp/issue-78.log 2>&1 &
(cd /tmp/issue-99 && codex --sandbox workspace-write exec 'Fix issue #99: <description>. Commit when done.') > /tmp/issue-99.log 2>&1 &
wait
```

After completion, push and open PRs, then clean up:

```bash
cd /tmp/issue-78 && git push -u origin fix/issue-78
gh pr create --repo user/repo --head fix/issue-78 --title 'fix: ...' --body '...'
cd ~/project && git worktree remove /tmp/issue-78
```

## Batch PR reviews

```bash
cd ~/project
git fetch origin '+refs/pull/*/head:refs/remotes/origin/pr/*'
codex exec 'Review PR #86. git diff origin/main...origin/pr/86' > /tmp/pr-86.log 2>&1 &
codex exec 'Review PR #87. git diff origin/main...origin/pr/87' > /tmp/pr-87.log 2>&1 &
wait
gh pr comment 86 --body "$(cat /tmp/pr-86.log)"
```

## Rules

1. **Git repo required** — Codex won't run outside a git directory. Use `mktemp -d && git init` for scratch
2. **Use `exec` for one-shots** — `codex exec "prompt"` runs and exits cleanly
3. **`--sandbox workspace-write` for building** — auto-approves changes within the sandbox (`--full-auto` is deprecated for this)
4. **Long tasks get their own terminal** — a herdr pane inside herdr, a backgrounded process with a log file outside it
5. **Be patient** — read the log or pane instead of killing a slow run
6. **Parallel is fine** — run multiple Codex processes at once for batch work
