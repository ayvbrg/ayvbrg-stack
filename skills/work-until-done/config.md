### 0. Resolve the config

**You own the session's ground truth. Resolve every row against this repo, then
write it down so no later step guesses.**

Run from the directory where the skill was invoked. This is the **root**.

Each row below resolves to a value and the source it came from. Take the first
source that exists; fall through only when it is absent. Write the result into
`STATE.md` as a `## Config` block before step 1, and read that block for the
rest of the session.

Prefer a **path** over a copy. A row whose answer already lives in a repo doc
records the path, and every agent that needs the answer reads it there. Copy a
value into the block only when no document states it.

#### Rows

| Row             | Resolution                                                                                                                                                                                       |
| --------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| `mode`          | `fast` when the invocation passed it; otherwise `reviewed`                                                                                                                                       |
| `fixer_cap`     | Ordinary fixer passes per scope in the reviewed lane. An integer the user stated before the session, otherwise `2`. Never a word                                                                  |
| `root`          | Absolute path of the invocation directory                                                                                                                                                        |
| `root_kind`     | `single-repo` when `root` is a Git repo; `multi-repo` when it is not and holds sibling clones                                                                                                    |
| `repos`         | The repos `tracker` names → `single-repo`: the one repo; `multi-repo`: every sibling clone under `root`. Absolute paths. Step 1 narrows this to the affected set                                 |
| `tracker`       | `docs/agents/issue-tracker.md` → the host in `git remote -v` (GitHub `gh`, GitLab `glab`) → local markdown under `.scratch/`                                                                     |
| `labels`        | `docs/agents/triage-labels.md` → `docs/agents/issue-tracker.md` → the defaults below                                                                                                             |
| `queue_label`   | The label meaning _queued for an implementation session_, from `labels`; default `ready-to-implement`                                                                                            |
| `claim_label`   | The label meaning _an agent session holds this issue_, from `labels`; default `agent-working`                                                                                                    |
| `standards`     | Per repo, ordered: `CODING_STANDARDS.md`, `CONTRIBUTING.md`, the repo's own `AGENTS.md` and `CLAUDE.md`, the root's if `multi-repo`. Absolute paths, present files only. Empty is a valid answer |
| `github_voice`  | `docs/agents/github.md` → `~/.agents/skills/GITHUB.md`. A repo doc that names the global contract resolves to both                                                                               |
| `ref_form`      | The closing keyword and cross-repo reference form from `tracker`; default `Closes #<n>` and `<owner>/<repo>#<n>` built from the remote                                                           |
| `install`       | Per repo, the command that makes a fresh worktree runnable                                                                                                                                       |
| `verify`        | Per repo, the commands a candidate must pass                                                                                                                                                     |
| `commit_prefix` | `RALPH:`                                                                                                                                                                                         |

A tracker doc that names the repos carrying issues wins over sibling discovery,
which would otherwise pull in clones that host no queue.

`standards` uses the discovery in `code-review` step 3, so the reviewers and the
config never diverge on what this repo documents. Follow every signpost here,
once, and record the files it reaches as well. Step 2 writes the result to
`inputs/standards.md` as a closed list, so no delegate crawls the docs tree
again.

#### Verification commands

`install` and `verify` come from the environment, in this order: the repo's own
instructions, then its task runner (`mise.toml`, `package.json` scripts,
`Makefile`, `justfile`), then its test and lint tooling.

A task runner defined at the root often hardcodes a per-repo directory, which
makes the task fail inside a worktree. Pin the raw command the task wraps, and
record that a worktree runs it with cwd set to the worktree.

#### Worktree root

Session worktrees live under `<root>/.workspaces/<slug>/`.

When `root_kind` is `single-repo`, that path sits inside the repo. Confirm Git
ignores `.workspaces/`; when it does not, add it to `.git/info/exclude`, which
keeps the session out of the working tree's status without a committed change.

#### Write the block

Record every row with its resolved value and source path. Where a row fell
through to a default, record the default and that nothing supplied it. A later
step reads that as a known gap rather than a configured choice.

**Complete when:** `STATE.md` holds a `## Config` block in which every row has a
resolved value and the source it came from, and the worktree root is writable
and ignored. Step 2 proves the pinned `install` and `verify` commands run
inside a provisioned worktree.
