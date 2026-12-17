---
name: plan-spec
description: Local plan, working-record, and lifecycle contract. Read before writing plan records, coordinating sessions, or moving a plan.
---

# Plan contract

Every `plan-*` skill reads this first, then the workspace's `docs/agents/issue-tracker.md`, which owns record filenames, indexes, and the shared-record lock. The [tracker template](../setup-ayvbrg-skills/issue-tracker-local.md#record-filenames) supplies the defaults. The tracker root is the one the workspace names, otherwise `git rev-parse --show-toplevel`. With no tracker, run [plan-init](../plan-init/SKILL.md).

## Layout and state

```text
.plans/
  README.md                         link-only index
  drafts|next|open|done|discarded/<slug-id>/
    plan.md  inbox.md  spec.md  tickets/<NN>-<slug>.md
    progress/  briefs/  notes/  decisions/
```

Create a folder only when the plan needs it. The folder is the state:

- `drafts`: intent and open questions.
- `next`: a settled spec and tickets from `plan-write`.
- `open`: assigned work, or a wait on a blocker, review, or rollout. Full-send or Full-stop may take an actionable draft straight here, with `plan.md` as its brief.
- `done`: evidence for the delivery gate, or the user's acceptance, recorded by `plan-sync`. A merged PR proves the merge, not a rollout.
- `discarded`: why the work stopped.

**Slug.** Short lowercase hyphenated words in the user's terms, such as `restore-login-after-timeout`. It is unique across states and stable through moves. The same intent reuses its plan.

**Move.** Move the whole folder with `test ! -e "$DEST" && test ! -L "$DEST" && mv -n "$SOURCE" "$DEST"`, then require `test ! -e "$SOURCE" && test -f "$DEST/plan.md"`. A collision stops the move. Then repair incoming links and the index.

## Plan and spec files

```text
# <Outcome>

ID: <slug-id>
Home: <repository or local project>
Created: YYYY-MM-DD
Main session: <harness and session ID>|unclaimed
Source: <request or link>
Depends on: <plan IDs or none>
Spec: spec.md|pending
PRs: <URLs or none>

## Request
## Current position
## Journal
## Delivery
## Resolution
```

- **Request:** the original request and its source links, as written.
- **Current position:** the blocker, the next action, and each active assignment with its writer, scope, worktree, and task handle. Update it in place.
- **Journal:** one dated entry per decision, assignment, check, or handoff, linking its evidence and labeled as an observation, hypothesis, agent choice, or user decision.
- **Delivery:** the gate, the PRs, the checked revisions, and rollout evidence. With no spec, the gate comes from the request, and code defaults to a ready PR.
- **Resolution:** written at closure.

`spec.md` is [to-spec](../to-spec/SKILL.md)'s template plus observable acceptance, a delivery gate, and exact verification commands with working directories and expected results. [To-tickets](../to-tickets/SKILL.md) writes slices under `tickets/`. A changed contract updates the spec and adds a Journal entry. Link tickets instead of copying them. Keep secrets and raw private chats out of every record. Commit plan records only when the delivery request includes them.

## Main thread and resumption

The main thread is the agent the user talks to, and `Main session` names the one writer of a plan's shared records. A worker is a delegate with a bounded brief and keeps its scope when its parent ends. The user's request to continue, dispatch, or change a plan claims it; a read-only request claims nothing. Earlier session IDs and `Owner` links are history, and a stale owner calls for a claim, never a duplicate plan. Current position is the handoff: before a session stops, it leaves Current position good enough that a fresh session can resume from the plan alone.

1. **Read** the plan, the open lines of its `inbox.md`, its latest progress, and the active assignments.
2. **Claim** under the shared-record lock. If `Main session` changed since you read it, reread and reconcile. Otherwise set it to this session's ID (the harness's own, or a session-local UUID) and journal the predecessor, the surviving assignments, and the next action.
3. **Write** only while you hold the lock and `Main session` still names you. A superseded thread keeps its results in its own progress record and yields. Hold the lock for the write alone, never across work, model calls, or waits.
4. **Respect writers.** A claim releases no code, branch, or worker file. Apply [Delegate's writer handoff](../delegate/SKILL.md#writer-handoff) before overlapping writes. A task whose lifecycle is live or unknown keeps its scope, so report its handle and continue with reads and disjoint work.

## Inbox

To ask a plan's main thread for something, append one line to that plan's `inbox.md`, creating the file if it is missing:

```text
- [ ] YYYY-MM-DD <sender>: <the ask in one or two sentences, with a link to its evidence>
```

Append only, and never edit another sender's line. The main thread reads the open lines every time it resumes the plan. It acts on each one, ticks it (`- [x]`), and journals the outcome in `plan.md`. A note to anyone outside this workspace needs the user's authorization.
