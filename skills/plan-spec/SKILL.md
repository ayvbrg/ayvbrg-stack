---
name: plan-spec
description: Read the local plan folder, file format, and lifecycle before another plan skill writes or moves a plan.
---

# Plan contract

Every other `plan-*` skill reads this first, then the workspace's `docs/agents/issue-tracker.md` when it exists. Run `ROOT=$(git rev-parse --show-toplevel)` and `cd "$ROOT"`, then `rg --files --hidden .plans -g '*.md' | sort` to discover existing records. When the local tracker is absent, the caller runs [plan-init](../plan-init/SKILL.md); `plan-init` runs setup directly. A repository's explicit existing tracker takes precedence until its owner chooses a migration.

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
  coordinators/<name>.md
  inbox/<name>.md
  handoffs/YYYY-MM-DD-<name>.md
```

Create `spec.md` only when a settled spec is written; create map and ticket directories only when needed. Move the **whole `<slug-id>` folder** on lifecycle changes. Derive the slug from the user's requested intent or outcome, using short lowercase words joined by hyphens: "restore login after timeout" becomes `restore-login-after-timeout`. Preserve the user's terms when possible. The `Home` field carries repository context; do not add a repository or area prefix, date, or generated ID to a new slug. Reuse an existing plan for the same intent; for a genuinely different request with a similar name, choose a distinguishing term from that request. Keep the slug stable through lifecycle moves. The folder is the state: `drafts` captures intent and uncertainty; `next` holds work marked ready, with a settled `spec.md`, tickets, and executable checks when prepared by `plan-write`; `open` has an assignment, blocker, review, or rollout wait; `done` has evidence for its declared delivery gate; `discarded` records why work stopped. `plan-dispatch` may take an actionable draft directly to `open` using `plan.md` as its brief. A merged PR alone does not prove a rollout. The slug ID stays unique across all states. `.plans/README.md` is an index, not another state store.

Before a move, set `SOURCE` and `DEST` to observed absolute plan folders. Run `test ! -e "$DEST" && test ! -L "$DEST" && mv -n "$SOURCE" "$DEST"`; then require `test ! -e "$SOURCE" && test -f "$DEST/plan.md"`. Repair links from `.plans/README.md` and coordinator notes; relative links inside the folder still work. Stop on a collision.

## Plan and spec files

`plan.md` is the work record. It begins with `# <Outcome>` and lines for `ID: <slug-id>`, `Home: <repository or local project>`, `Created: YYYY-MM-DD`, `Source: <request or link>`, `Depends on: <plan IDs or none>`, `Spec: spec.md|pending`, and `PRs: <URLs or none>`. Use Request, Current position, Journal, Delivery, and Resolution sections. Current position names the owner, blocker, and next action; update it in place. Add dated Journal entries for decisions, assignments, checks, and handoffs with links to evidence. Keep the original request and distinguish observations, agent choices, and user decisions. Delivery records the declared gate, actual PRs, checked revisions, and rollout evidence. When no spec exists, `plan-dispatch` derives that gate from the request, defaulting coding work to a ready PR. Link tickets and the map rather than copying their contents. Do not record secrets or raw private chats.

`spec.md` is the settled build contract written by [to-spec](../to-spec/SKILL.md): problem, solution, user stories, implementation and testing decisions, out of scope, observable acceptance, a declared delivery gate, and exact verification commands with working directories and expected results. [To-tickets](../to-tickets/SKILL.md) reads it and writes implementation slices under `tickets/`. Multi-PR work declares `Delivery mode: multi-PR` and maps every ticket to one PR in `## Delivery phases`, including phase dependencies and checks. Update the spec when the contract changes; append the reason and link in `plan.md`. Planning, grilling, and Wayfinder sessions may update the work record or their own artifacts, but a `plan-*` command never invokes grilling or Wayfinder on its own.

## Coordinator contract

Read the workspace's `docs/agents/issue-tracker.md` for coordinator ownership, inbox messages, and session handoffs. `plan-status` reads without repair; writing skills keep plan links and coordinator notes current. Do not commit or publish plan records unless the user's delivery request includes them.
