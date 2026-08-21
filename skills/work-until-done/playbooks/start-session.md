### Start or resume the session

**You own the session boundary. Recover durable state, claim the exact issue
set, and provision clean integration worktrees.**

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

| State evidence                                                                  | Continue at               |
| ------------------------------------------------------------------------------- | ------------------------- |
| No `## Config` block in state                                                   | Step 0, resolve config    |
| No session state, or planned issues lack live claims                            | Step 1, select and plan   |
| All issues are claimed, but an integration worktree is missing or unprovisioned | Step 2, provision         |
| A planned issue-repo scope has no candidate SHA                                 | Step 3, implement         |
| A returned candidate lacks current gate evidence                                | Step 4, gate              |
| `mode: reviewed`, and a gated candidate is not approved, split, or blocked      | Step 5, review            |
| `mode: fast`, and a gated candidate is not gate-clean or blocked                | Step 5, carry the gate    |
| Every scope in the dependency batch is cleared or split, but not integrated     | Step 6, merge batch       |
| The integration head is not cleared against the current `origin/main`           | Step 7, clear integration |
| A cleared integration SHA has no current pull request                           | Step 8, publish           |
| Every affected repo has a recorded pull request                                 | Step 9, finish            |

#### State

Create `.workspaces/<slug>/STATE.md` before implementation. Update it after
every claim, dispatch, return, review, fix, merge, and pull request. It lives
outside every repo and is never committed.

Record:

- the mode, the issue set, parent spec URLs, dependency batches, delegation
  preset, resolved role map, model policy, and concurrency cap
- each repo's integration branch, worktree, base SHA, cleared candidate SHA,
  install command, and verification commands
- each issue-repo scope's worktree, branch, base SHA, candidate SHA, review
  rounds, fixer passes used, and status
- each scope's convergence rows with Critical count, Warning count, and
  `git diff --shortstat` over base
- each distinct gate or reviewer finding with a scope-qualified stable ID,
  first-seen round and source, candidate SHA, original finding block, reporters,
  and disposition: open, fixed with SHA, deferred to a follow-up, or refuted
  with evidence
- blockers, verification failures, agent IDs, model deviations, delegation
  run-record paths with native usage, and pull request URLs

Use these scope statuses: `planned`, `claimed`, `implementing`, `reviewing`,
`fixing`, `approved`, `gate-clean`, `split`, `merged`, `blocked`, and
`pr-raised`. A scope reaches `approved` only through the reviewed lane and
`gate-clean` only through the fast lane, so the status names which bar it
met.

When the same defect family is confirmed in two issue candidates, add one
imperative rule to `.workspaces/<slug>/SESSION_NOTES.md`. Pass the full file to
later implementers and fixers. Report those rules as proposed additions to
whichever standards source owns review feedback, and leave that source
unchanged during the session.

#### 1. Select and plan issues

Use supplied issue refs or URLs. Otherwise query the queue across every repo in
`repos` for open issues that carry `queue_label` and lack `claim_label`, then
ask the user to confirm the set. The tracker doc owns the query's exact form,
including whatever filter syntax its CLI requires.

Read each issue and its comments, parent spec, affected repo instructions, and
relevant decision records. Keep issue and spec URLs for subagents. Step 2
materialises each issue and spec once under `inputs/`; implementation and
review agents read those files, not the tracker and not pasted bodies.

Run `../prompts/plan.md` through the selected delegation preset with all issue
bodies.
Use its final slug. If that slug belongs to an unrelated session, append the
shortest unique suffix and record the choice.

Before claiming an issue:

1. Read its current labels through the tracker.
2. Skip issues with sub-issues. Plan their implementation issues instead.
3. Search open pull request bodies for the issue number. Pause before
   duplicating work covered by a pull request.
4. Pause before taking an issue that already carries `claim_label`.

Claim every planned issue before provisioning by adding `claim_label` through
the tracker's label operation. Create that label first when the tracker has not
defined it yet.

Add `claim_label` beside `queue_label` rather than swapping it. The label is
the claim, so it stands alone without a claim comment. Leave dropped issues
unclaimed.

Complete step 1 when every issue has a URL, parent spec URL or `none`, affected
repos, dependency batch, and live claim in state.

#### 2. Provision integration worktrees

Provision affected repos in parallel from their clones:

```bash
git -C <repo> fetch origin
git -C <repo> worktree add <root>/.workspaces/<slug>/<repo> \
  -b sess/<slug> origin/main
```

An existing branch or worktree is a resume signal. Confirm it belongs to this
session before reuse. Only the orchestrator and a fixer dispatched for the
integrated scope edit an integration worktree.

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
- `spec-<n>.md`: each distinct parent spec, same shape.
- `standards.md`: the Config block's `standards` row as absolute paths, with
  every signpost already followed and its targets listed. This list is closed.
  A delegate reads these files and nothing further from docs.
- `diff-<repo>-<from7>..<to7>.patch`: written per review round by step 5.

Complete step 2 when every integration worktree has its recorded branch and
SHA, valid env links, dependencies, and runnable verification commands, and
`inputs/` holds every issue, spec, and the standards list.

**Complete when:** claimed issues, delegation preset, model policy, integration
worktrees, and pinned verification commands are recorded in `STATE.md`.
