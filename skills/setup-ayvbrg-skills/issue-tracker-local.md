# Local issue tracker

This repository uses `.plans/` as its local issue tracker. This document supplies the tracker-specific operations called for by `wayfinder`, `to-spec`, and `to-tickets`. Their generic GitHub labels and `.scratch/` example paths map to the local files and statuses below. GitHub issues are source links when supplied; GitHub PRs deliver code. Run `git rev-parse --show-toplevel` to locate the repository, then read the installed `plan-spec` skill for the lifecycle contract.

## Plan folder and lifecycle

Each plan is one `.plans/<state>/<slug-id>/` folder. The states are `drafts`, `next`, `open`, `done`, and `discarded`. For a new plan, derive `<slug-id>` from the user's requested intent or outcome in short lowercase hyphenated words, such as `restore-login-after-timeout`. Keep repository context in `Home`, reuse an existing plan for the same intent, and keep the slug stable and unique across states. Create only children the plan needs:

```text
.plans/<state>/<slug-id>/
  plan.md
  spec.md
  map/map.md
  map/issues/<NN>-<slug>.md
  map/research/<NN>-<slug>.md
  tickets/<NN>-<slug>.md
```

`plan.md` is the work record. It holds the original request, links to `spec.md`, map, and tickets, a current owner/blocker/next action, dated Journal entries, PRs, delivery evidence, and resolution. `spec.md` is the settled build contract and exists only after `to-spec` runs. Use `rg --files --hidden .plans -g 'plan.md' | sort` to find plans and `rg --files --hidden "$PLAN_DIR" -g '*.md' | sort` to inspect one. For a state transition set `SOURCE` and `DEST` to observed absolute plan folders; run `test ! -e "$DEST" && test ! -L "$DEST" && mv -n "$SOURCE" "$DEST"`, then require `test ! -e "$SOURCE" && test -f "$DEST/plan.md"`. Refresh `.plans/README.md` and coordinator notes.

## Status vocabulary

The imported `to-spec` and `to-tickets` skills use the triage role `ready-for-agent`. In this local tracker, write it as `Status: ready-for-agent` in the spec or ticket file; it is a line in Markdown, not a GitHub label. Ticket execution may then use `blocked`, `in-progress`, or `done`. The plan folder's `drafts`, `next`, `open`, `done`, or `discarded` state is separate from these file statuses. If a triage skill is installed later, document its additional roles separately in `docs/agents/triage-labels.md`.

## Spec and implementation ticket operations

`to-spec` publishes the selected plan's `spec.md`, not a separate issue. Use its template as top-level sections and add observable acceptance, a declared delivery gate, and exact verification commands, working directories, and expected results. Map its `ready-for-agent` label to `Status: ready-for-agent` near the top of `spec.md`. Keep the original request and subsequent work in `plan.md`; add a dated Journal link when the spec is created or materially revised. `plan-write` moves the folder to `next` only after the spec and tickets are ready. If no plan exists, use `plan-add` to create a draft first.

`to-tickets` reads `spec.md` and publishes one file per ticket under the **same** plan folder's `tickets/`. This configured path replaces the skill's generic `.scratch/<feature-slug>/issues/` example. Set `PLAN_DIR` to the observed absolute plan folder, run `mkdir -p "$PLAN_DIR/tickets"` and `rg --files --hidden "$PLAN_DIR/tickets" | sort`, and name files `<NN>-<slug>.md` in dependency order. Use the skill's local ticket template with `Spec: ../spec.md`, `Status: blocked|ready-for-agent|in-progress|done`, and `Blocked by: <ticket IDs>|none`. The frontier is tickets whose blockers are done. Keep existing IDs, statuses, and evidence on reruns; link tickets from `plan.md`. Local status lines replace triage labels. `to-tickets` does not move or close the parent plan.

For execution in Codex, invoke `$ayvbrg-mode dispatch plan <slug-id>` or `$ayvbrg-mode implement <slug-id>`. Both route to its Plan dispatch playbook. It reads `plan.md` first, then uses a settled `spec.md` and ticket graph when both exist. A spec with `Delivery mode: multi-PR` and `## Delivery phases` opens one PR per phase according to its dependency graph. When either spec or tickets are absent, `plan.md` is the work brief and any available artifacts are supporting evidence; actionable drafts can move directly to `open`. Planning sessions remain separately invoked. The coding run leaves the plan `open` after opening PRs. Run `plan-sync` later to check the applicable delivery gate and close the plan when its evidence is complete.

## Wayfinding operations

The map issue labelled `wayfinder:map` is `$PLAN_DIR/map/map.md`; its child issues are `$PLAN_DIR/map/issues/<NN>-<slug>.md`. If no draft owns the destination, run `plan-add` first. Set `PLAN_DIR` to that observed folder; run `mkdir -p "$PLAN_DIR/map/issues" "$PLAN_DIR/map/research"` and `rg --files --hidden "$PLAN_DIR/map/issues" -g '*.md' | sort`. Put the map's Destination, Notes, Decisions so far, Not yet specified, and Out of scope in `map.md`. A child file has `Type: research|prototype|grilling|task`, `Status: open|claimed|resolved|out-of-scope`, `Claimed by: <session or none>`, and `Blocked by: <IDs>|none`, then `## Question`. These lines replace labels, assignee, open/closed state, and native blocking. Claim before work by writing the session ID and `Status: claimed`. The frontier is open, unclaimed children with every blocker resolved.

Resolve a child by adding `## Answer` with evidence, setting `Status: resolved`, and adding one title-linked gist to the map's Decisions so far. Use `Status: out-of-scope` with a reason in the map when ruled out. For local research, the coordinator calls the existing `research` skill with one exclusive `$PLAN_DIR/map/research/<NN>-<slug>.md` path. That skill dispatches a background agent using the `research` row in the delegate table (`gpt-6-luna`, effort `high`, runner `codex`); the local note replaces Wayfinder's generic throwaway research branch. An already-dispatched research worker writes its note directly without nested delegation. The coordinator alone updates map and ticket status after accepting the result. Link prototypes from the relevant decision ticket.

## Coordinators and inbox

The workspace coordinator owns plan state, `.plans/README.md`, `.plans/coordinators/workspace.md`, and `.plans/inbox/workspace.md`. The note tracks Goal, PRs, Open, Next, Drafts, Done, Links, Research, Last checked, and Next action. Create `.plans/coordinators/<name>.md` and `.plans/inbox/<name>.md` for an area coordinator only when that role is assigned. At the start of each coordinator turn, read that coordinator's note and inbox.

The sender writes one dated line in the recipient's inbox as `- [ ] YYYY-MM-DD | <sender> | <plan link> | <decision or action>`. The recipient records the outcome in the plan, changes the line to `- [x]`, and replies in the sender's inbox when needed. Workers report through their task result; the coordinator records accepted evidence. Update the plan, `.plans/README.md`, and coordinator note in the same turn as each state transition. The filesystem inbox reaches only coordinators sharing this workspace. Record cross-repository waits in the plan with the real owner and source link; use the real work channel only when the user authorizes a message.

## Session handoffs

When a session hands work to a successor, write `.plans/handoffs/YYYY-MM-DD-<name>.md`. Put `From`, `To`, `Date`, and `Why` at the top, followed by active plan links, worker or task IDs, grants, dirty worktrees, evidence, and the first resume action. The successor reads the handoff, coordinator note, inbox, and active plans before changing state. Setup creates the handoffs directory; create a handoff file only for an actual transfer.
