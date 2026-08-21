### Start or resume the session

**You own the session boundary. Recover durable state, plan the exact scope
set, claim it, and provision clean integration worktrees.**

Run from the root recorded in the Config block. Confirm the tracker's CLI is
authenticated and every clone in `repos` exists.

Read every standards source in the Config block before planning, following each
signpost through to what it points at. Read an affected repo's own instructions
once the planner identifies it.

If `.workspaces/<slug>/STATE.md` exists, read it first and trust it over
conversation history. Reuse only worktrees that belong to the same session.

#### Resume router

Resume at the first row whose evidence is incomplete. Completed mutations stay
complete.

| State evidence                                                                     | Continue at          |
| ---------------------------------------------------------------------------------- | -------------------- |
| No `## Config` block in state                                                      | Step 0, config       |
| No scope table, or a planned tracker issue lacks a live claim                      | Step 1, plan         |
| An affected repo has no provisioned integration worktree                           | Step 2, provision    |
| A scope whose dependencies are merged has no candidate SHA                         | Step 3, implement    |
| A returned candidate lacks current gate evidence                                   | Step 4, gate         |
| A gated scope is not merged                                                        | Step 5, merge        |
| A repo with every scope merged or blocked has no review verdict on its current HEAD | Step 6, review       |
| `publish: pr`, and a reviewed repo has no current pull request                     | Step 7, publish      |
| Every affected repo has a pull request, or `publish: branch`                       | Step 8, finish       |

#### State

Update `.workspaces/<slug>/STATE.md` after every claim, dispatch, return, gate,
merge, review, and pull request. It lives
outside every repo and is never committed.

Record:

- the inputs, the scope table with dependencies, and the concurrency cap
- each repo's integration branch, worktree, base SHA, install command,
  verification commands, reviewed SHA, and status
- each scope's source, worktree, branch, base SHA, candidate SHA, fixer passes
  used, and status
- each confirmed finding with severity, location, and disposition: fixed with
  SHA, refuted with evidence, or deferred with reason
- blockers, verification failures, agent IDs, delegation run-record paths, and
  pull request URLs

Scope statuses: `planned`, `claimed`, `implementing`, `merged`, `blocked`.
Repo statuses: `building`, `reviewed`, `pr-raised`, `blocked`.

#### 1. Plan the scopes

Take the inputs the invocation supplied. With issue refs or URLs, read each
issue, its comments, parent spec, and relevant decision records. With a spec,
read it and the decision records it names. With nothing, query the queue across
every repo in `repos` for open issues that carry `queue_label` and lack
`claim_label`, then ask the user to confirm the set. The tracker doc owns the
query's exact form.

Run `../prompts/plan.md` with the full issue bodies or the spec text. Use its
final slug. When it differs from the Config block's slug, rename
`.workspaces/<old>/` to `.workspaces/<new>/` and update the row. If that slug belongs to an unrelated session, append the shortest
unique suffix and record the choice. Scope ids (`<scope-id>`) are `issue-<n>` for an issue
scope and `scope-<n>` for a spec scope; an issue touching two repos yields
`issue-<n>-<repo>`.

Before claiming a tracker issue:

1. Read its current labels through the tracker.
2. Skip issues with sub-issues. Plan their implementation issues instead.
3. Search open pull request bodies for the issue number. Pause before
   duplicating work covered by a pull request.
4. Pause before taking an issue that already carries `claim_label`.

Claim every planned tracker issue before provisioning by adding `claim_label`
beside `queue_label`. Create the label first when the tracker lacks it. The
label is the claim, so no claim comment is needed. Leave dropped issues
unclaimed.

Complete step 1 when every scope has a source, repo, acceptance criteria,
dependency list, and, for a tracker issue, a live claim in state.

#### 2. Provision integration worktrees

Provision affected repos in parallel from their clones:

```bash
git -C <repo> fetch origin
git -C <repo> worktree add <root>/.workspaces/<slug>/<repo> \
  -b sess/<slug> origin/main
```

An existing branch or worktree is a resume signal. Confirm it belongs to this
session before reuse. Only the orchestrator and a fixer dispatched for the
integrated repo edit an integration worktree.

Symlink every gitignored `.env` and `.env.*` file from the clone into the
same relative path in each worktree. Link any ignored local-environment file
required by repo instructions. Search recursively. For each path:

1. Resolve the source to an absolute base-clone path.
2. Confirm Git ignores the destination.
3. Create missing parent directories.
4. Refuse to replace a regular file. Use `ln -sfn` only when the destination is
   absent or already a symlink.

Report link counts only. A missing source, unignored destination, or regular
file collision blocks provisioning. Treat linked files as read-only.

Run each repo's pinned `install` and `verify` commands from the Config block
with the worktree as cwd, and record that they pass there. Where a task runner
only works from the root, the block already holds the raw command it wraps.

##### Session inputs

Delegates re-fetched the same five issues 205 times in one session. Write
every shared input once to `.workspaces/<slug>/inputs/` and hand delegates
the paths:

- `issue-<n>.md`: ref, title, URL, labels, body, and every comment, from the
  tracker. Refresh a file only when the orchestrator learns the issue changed,
  and note the refresh in `STATE.md`.
- `scope-<n>.md`: for a spec scope, the planner's acceptance criteria and the
  spec sections they came from.
- `spec-<n>.md`: each distinct spec, same shape as an issue file.
- `standards.md`: the Config block's `standards` row as absolute paths, with
  every signpost already followed and its targets listed. This list is closed.
- `diff-<repo>-<from7>..<to7>.patch`: written once per repo by step 6.

Complete step 2 when every integration worktree has its recorded branch and
SHA, valid env links, dependencies, and runnable verification commands, and
`inputs/` holds every issue, scope, spec, and the standards list.

**Complete when:** the scope table, claims, integration worktrees, and pinned
verification commands are recorded in `STATE.md`.
