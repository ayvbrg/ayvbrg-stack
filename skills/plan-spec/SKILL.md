---
name: plan-spec
description: Read the local plan, working-record, and lifecycle contract before writing records, coordinating sessions, or moving a plan.
---

# Plan contract

Every other `plan-*` skill reads this first, then the workspace's `docs/agents/issue-tracker.md` when it exists. Resolve `ROOT` from the workspace instructions or an explicit tracker path. Otherwise use `git rev-parse --show-toplevel`. From that root, run `rg --files --hidden .plans -g '*.md' | sort` to discover existing records. A workspace tracker can live outside Git or above a product worktree. When the local tracker is absent, the caller runs [plan-init](../plan-init/SKILL.md); `plan-init` runs setup directly. A workspace's explicit existing tracker takes precedence until its owner chooses a migration.

## Layout and state

```text
.plans/
  README.md
  drafts|next|open|done|discarded/<slug-id>/
    plan.md
    spec.md
    map/map.md
    map/issues/<NN>-<slug>.md
    map/research/<NN>-<slug>.md
    tickets/<NN>-<slug>.md
    progress|briefs|notes|decisions/
      README.md
      <timestamp>-<session-id>-<slug>.<ext>
  inbox/
    workspace.md
    <timestamp>-<session-id>-<slug>.md
  handoffs/
    README.md
    <timestamp>-<session-id>-<slug>.md
```

Create `spec.md` only when a settled spec is written; create map and ticket directories only when needed. Move the **whole `<slug-id>` folder** on lifecycle changes. Derive the slug from the user's requested intent or outcome, using short lowercase words joined by hyphens: "restore login after timeout" becomes `restore-login-after-timeout`. Preserve the user's terms when possible. The `Home` field carries repository context; do not add a repository or area prefix, date, or generated ID to a new slug. Reuse an existing plan for the same intent; for a genuinely different request with a similar name, choose a distinguishing term from that request. Keep the slug stable through lifecycle moves. The folder is the state: `drafts` captures intent and uncertainty; `next` holds work marked ready, with a settled `spec.md`, tickets, and executable checks when prepared by `plan-write`; `open` has an assignment, blocker, review, or rollout wait; `done` has evidence for its declared delivery gate or records explicit user acceptance under `plan-sync`; `discarded` records why work stopped. `plan-dispatch` may take an actionable draft directly to `open` using `plan.md` as its brief. A merged PR alone does not prove a rollout. The slug ID stays unique across all states. `.plans/README.md` is an index, not another state store.

Before a move, set `SOURCE` and `DEST` to observed absolute plan folders. Run `test ! -e "$DEST" && test ! -L "$DEST" && mv -n "$SOURCE" "$DEST"`; then require `test ! -e "$SOURCE" && test -f "$DEST/plan.md"`. Repair incoming links under the tracker's ownership and index rules. Relative links inside the folder still work. Stop on a collision.

## Plan and spec files

`plan.md` is the work record. It begins with `# <Outcome>` and lines for `ID: <slug-id>`, `Home: <repository or local project>`, `Created: YYYY-MM-DD`, `Main session: <harness and session ID>|unclaimed`, `Source: <request or link>`, `Depends on: <plan IDs or none>`, `Spec: spec.md|pending`, and `PRs: <URLs or none>`. Use Request, Current position, Journal, Delivery, and Resolution sections. Current position names the blocker, next action, and active assignments with their writer, scope, worktree, host, and lifecycle handle; update it in place. Add dated Journal entries for decisions, assignments, checks, and handoffs with links to evidence. Keep the original request and distinguish observations, agent choices, and user decisions. Delivery records the declared gate, actual PRs, checked revisions, and rollout evidence. When no spec exists, `plan-dispatch` derives that gate from the request, defaulting coding work to a ready PR. Link tickets and the map rather than copying their contents. Do not record secrets or raw private chats.

`spec.md` is the settled build contract written by [to-spec](../to-spec/SKILL.md): problem, solution, user stories, implementation and testing decisions, out of scope, observable acceptance, a declared delivery gate, and exact verification commands with working directories and expected results. [To-tickets](../to-tickets/SKILL.md) reads it and writes implementation slices under `tickets/`. Multi-PR work declares `Delivery mode: multi-PR` and maps every ticket to one PR in `## Delivery phases`, including phase dependencies and checks. Update the spec when the contract changes; append the reason and link in `plan.md`. Planning, grilling, and Wayfinder sessions may update the work record or their own artifacts, but a `plan-*` command never invokes grilling or Wayfinder on its own.

## Main thread and resumption

The main thread is the agent the user is speaking to. A worker is a delegate that a main thread spawns with a bounded brief. Loading mode or finding another session's records changes neither role. A worker keeps its assigned scope when its parent ends.

A user request to continue, dispatch, or change a selected plan authorizes the current main thread to resume within that request's scope and delivery limits. The old session does not have to write or accept a handoff. Session IDs, old `Owner` links, and coordinator records are provenance, not an admission gate. A stale or missing owner record alone is not evidence of a running writer and never requires a duplicate plan. This rule supersedes the former coordinator-handoff gate in generated tracker documents; preserve their paths, delivery gates, and other workspace constraints.

1. Read the plan, latest progress, any supplied handoff, and relevant inbox messages. Inspect recorded active assignments, including direct work by the previous main thread. A user's report that the previous conversation ended establishes that conversation's end; inspect surviving delegates separately. Keep completed work and the recorded next action.
2. Identify this session using the active harness's own ID, not an inherited cross-harness parent's ID. Use a session-local UUID when none is available. Under the tracker's shared-record lock, compare the previously observed `Main session` or legacy `Owner` with its current value. If it changed, reread the plan and reconcile before retrying. Otherwise set `Main session` to this session and add one Journal entry recording the user's continuation, predecessor, surviving assignments, and next action. Preserve a replaced `Owner` link in that entry, even when its target is missing. Repeated pickup by the same session reuses its records and next step.
3. Before each shared plan, spec, map, ticket, or lifecycle write, hold the same lock and require `Main session` still names this session. A superseded thread keeps pending results in its own progress or notes record and yields shared writes. For the default tracker, [the existing index lock](../setup-ayvbrg-skills/issue-tracker-local.md#indexes) also covers these short record updates and claims. This extends legacy index-only copies of that lock; keep any workspace's alternative serialization procedure. Hold no lock during task execution, model calls, or waits.
4. A plan claim does not release code, branches, or worker-owned files. Apply [Delegate's writer handoff](../delegate/SKILL.md#writer-handoff) before overlapping writes. Use each recorded native task, CLI process, or Herdr pane's observed lifecycle on its recorded host. A merged PR, absent result, old timestamp, or ended parent alone does not prove its delegates stopped. Live or unknown tasks retain only their affected scope; report the exact handle and missing release evidence and continue accessible reads or disjoint work. Stop only an owned task within existing authorization, then collect its termination.

Read-only requests make no claim or tracker writes. Resumption preserves user-reserved operations and communication permissions. It supplies no new authority for publication, merging, deployment, deletion, or messages. Existing handoffs and `.plans/coordinators/` records remain context; new work needs only the plan and its session-owned progress, briefs, or notes.

## Working records and coordination

Read the workspace's `docs/agents/issue-tracker.md` before writing notes, progress, briefs, inbox messages, or handoff notes. The [tracker template](../setup-ayvbrg-skills/issue-tracker-local.md#record-filenames) supplies defaults when setting up or migrating that contract. It owns session filenames, record paths, TOCs, shared-index writes, and the shared-record lock. Main-thread resumption follows the rule above. Create record directories and their TOCs only when needed. Keep plan, spec, map, and ticket identities stable.

`plan-status` reads without repair. Writing skills maintain their own records and update shared TOCs under the tracker contract. Do not commit or publish plan records unless the user's delivery request includes them.
