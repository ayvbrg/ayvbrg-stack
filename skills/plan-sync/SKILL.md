---
name: plan-sync
description: Reconcile open local plans with PRs, CI, reviews, rollout evidence, and declared delivery gates.
---

# Reconcile delivery

1. **Read.** [Plan spec](../plan-spec/SKILL.md), the tracker, each open `plan.md` with its `spec.md` and tickets, progress, and relevant inbox messages.
2. **Gather evidence.** For each recorded PR run `gh pr view "$URL" --json state,mergedAt,headRefOid,url` and `gh pr checks "$URL"`. Read worker results and linked rollout or operator evidence. Test every carried blocker against newer progress, worker results, and plans that share its source issue or PR, and cite what still supports it. Report evidence this host cannot reach separately from a check nobody ran.
3. **Judge against the gate.** Use the spec's acceptance and delivery gate, otherwise the request and the gate in `plan.md` Delivery. An opened PR, a green check, or a merge proves only its own gate. Under `Delivery mode: multi-PR`, every phase needs its own PR and evidence for its own gate, plus the program-level acceptance. A parent PR's checks prove nothing for a child phase.
4. **Record.** Claim the plan per [Main thread and resumption](../plan-spec/SKILL.md#main-thread-and-resumption). Update Current position, Journal, and Delivery with the verified PR state, revision, checks, review, release order, blockers, owner, and next action.
5. **Keep waiting work open.** Send its worker a bounded review or CI follow-up through the active task channel. For a dependency owned by another main thread, write an inbox message addressed to that plan ID under the tracker's rules and link it from the plan. The filesystem inbox reaches threads in this workspace. A message outside it needs the user's authorization.
6. **Close.** Take the first case that applies, then update `.plans/README.md` under the shared-record lock in the same turn.
   - The gate has evidence: write Resolution with PR URLs, tested revisions, exact commands and results, and remaining follow-up. Move `open/<slug-id>` to `done/<slug-id>` with plan-spec's move.
   - The user accepts the work and directs closure: that acceptance is the gate. Record the instruction, the accepted scope, its supporting evidence, and the criteria left unverified in Resolution, keep each check result and ticket's evidence, and move to `done`.
   - The work is abandoned: record why and move to `discarded/<slug-id>`.
7. **Return** what changed and what still waits.
