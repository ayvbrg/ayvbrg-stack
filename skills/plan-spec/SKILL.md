---
name: plan-spec
description: Read the local plan, working-record, and lifecycle contract before writing records, coordinating sessions, or moving a plan.
---

# Plan contract

Every `plan-*` skill reads this first, then the workspace's `docs/agents/issue-tracker.md`. The tracker owns record filenames, working-record paths, indexes, the inbox, handoffs, and the shared-record lock. The [tracker template](../setup-ayvbrg-skills/issue-tracker-local.md#record-filenames) supplies those defaults for a workspace without one.

Resolve the tracker root from the workspace instructions or an explicit tracker path, otherwise `git rev-parse --show-toplevel`. A workspace's existing tracker wins until its owner migrates it. With no tracker, run [plan-init](../plan-init/SKILL.md). List records with `rg --files --hidden .plans -g '*.md' | sort`.

## Layout and state

```text
.plans/
  README.md
  drafts|next|open|done|discarded/<slug-id>/
    plan.md
    spec.md
    tickets/<NN>-<slug>.md
    progress|briefs|notes|decisions/
  inbox/
  handoffs/
```

Create each child only when the plan needs it. The tracker names the files inside the record, inbox, and handoff folders. A `map/` folder in an older plan is source material.

The folder is the state. `.plans/README.md` is a link-only index of it.

| State | Holds |
| --- | --- |
| `drafts` | Intent and open questions. |
| `next` | Ready work: a settled `spec.md`, tickets, and executable checks from `plan-write`. |
| `open` | Assigned work, or a wait on a blocker, review, or rollout. |
| `done` | Evidence for the declared delivery gate, or the user's acceptance recorded by `plan-sync`. |
| `discarded` | Why the work stopped. |

Autopilot may take an actionable draft straight to `open` with `plan.md` as its brief. A merged PR proves the merge, not a rollout.

**Slug.** Short lowercase hyphenated words from the user's intent, in the user's terms: "restore login after timeout" becomes `restore-login-after-timeout`. Repository context goes in `Home`. The slug is unique across all states and stable through moves. The same intent reuses its existing plan.

**Move.** A lifecycle change moves the whole `<slug-id>` folder. Set `SOURCE` and `DEST` to observed absolute plan folders and run `test ! -e "$DEST" && test ! -L "$DEST" && mv -n "$SOURCE" "$DEST"`, then require `test ! -e "$SOURCE" && test -f "$DEST/plan.md"`. A collision stops the move. Afterwards repair incoming links and the index under the tracker's rules.

## Plan and spec files

`plan.md` is the work record:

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

- **Request** keeps the original request and its source links as written.
- **Current position** names the blocker, the next action, and each active assignment with its writer, scope, worktree, host, and lifecycle handle. Update it in place.
- **Journal** takes one dated entry per decision, assignment, check, and handoff, with a link to its evidence. Label each entry as an observation, a hypothesis, an agent choice, or a user decision.
- **Delivery** records the declared gate, the PRs, the checked revisions, and rollout evidence. With no spec the gate comes from the request, and coding work defaults to a ready PR.
- **Resolution** is written at closure.

Link tickets instead of copying them. Secrets and raw private chats stay out of every record.

`spec.md` is the settled build contract, written by [to-spec](../to-spec/SKILL.md) once the work is settled. Beyond that skill's template it carries observable acceptance, a declared delivery gate, and exact verification commands with working directories and expected results. [To-tickets](../to-tickets/SKILL.md) reads it and writes implementation slices under `tickets/`. Multi-PR work declares `Delivery mode: multi-PR` and maps every ticket to one PR in `## Delivery phases`, with phase dependencies and checks. A changed contract updates the spec and appends the reason to the Journal.

Plan records are committed or published only when the user's delivery request includes them.

## Main thread and resumption

The main thread is the agent the user is speaking to. A worker is a delegate it spawns with a bounded brief, and a worker keeps its scope when its parent ends. `Main session` names the one writer of a plan's shared records.

The user's request to continue, dispatch, or change a plan is enough to claim it. Earlier session IDs, `Owner` links, handoffs, and `.plans/coordinators/` records are history. A stale or missing owner calls for a claim, never a duplicate plan.

1. **Read.** The plan, its latest progress, any supplied handoff, relevant inbox messages, and the recorded active assignments, including the previous main thread's direct work. Keep completed work and the recorded next action.
2. **Claim.** Identify this session by the active harness's own ID, or a session-local UUID when it has none. Under the tracker's shared-record lock, compare the `Main session` (or legacy `Owner`) you read with its current value. If it changed, reread the plan and reconcile. Otherwise set `Main session` to this session and add one Journal entry with the user's continuation, the predecessor and its replaced `Owner` link, the surviving assignments, and the next action. The same session picking up again reuses its records.
3. **Write.** Before each write to the plan, spec, a ticket, or the lifecycle, hold the lock and require that `Main session` still names this session. A superseded thread keeps its results in its own progress or notes record and yields. Hold the lock only for the record update, outside task execution, model calls, and waits. The default tracker's [index lock](../setup-ayvbrg-skills/issue-tracker-local.md#indexes) covers these updates.
4. **Respect writers.** A claim releases no code, branch, or worker-owned file. Apply [Delegate's writer handoff](../delegate/SKILL.md#writer-handoff) before overlapping writes. Check each recorded task, process, or pane on its recorded host. A merged PR, an old timestamp, an absent result, or an ended parent leaves its lifecycle unknown. A live or unknown task keeps its scope: report its handle and the missing release evidence, and continue with reads and disjoint work. Stop a task only when you own it and the authorization covers it, then collect its termination.

A read-only request claims nothing and writes nothing.
