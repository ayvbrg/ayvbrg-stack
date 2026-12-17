---
name: plan-sync
description: Reconcile open local plans with PRs, CI, reviews, rollout evidence, and declared delivery gates.
---

# Reconcile delivery

1. **Read** [plan-spec](../plan-spec/SKILL.md), the tracker, and each open plan with its spec, tickets, progress, and the open lines of its `inbox.md`.
2. **Gather evidence.** For each PR, run `gh pr view "$URL" --json state,mergedAt,headRefOid,url` and `gh pr checks "$URL"`. Read worker results and rollout evidence. Recheck every carried blocker against newer evidence. Report what this host cannot reach separately from a check nobody ran.
3. **Judge** against the spec's acceptance and delivery gate, otherwise the gate in Delivery. A PR, a green check, or a merge proves only its own gate.
4. **Record.** Claim the plan per [Main thread and resumption](../plan-spec/SKILL.md#main-thread-and-resumption) and update Current position, Journal, and Delivery with the PR state, revision, checks, review, blockers, and next action.
5. **Keep waiting work open.** Send its worker a bounded follow-up, or append a line to the `inbox.md` of a plan another main thread owns. A message outside this workspace needs the user's authorization.
6. **Close** on the first case that applies, and update `.plans/README.md` under the lock in the same turn.
   - The gate has evidence: write Resolution with the PRs, tested revisions, commands and results, and follow-ups, then move the plan to `done`.
   - The user accepts the work and directs closure: record the acceptance, its scope, and the criteria left unverified in Resolution, then move to `done`.
   - The work is abandoned: record why and move to `discarded`.
7. **Return** what changed and what still waits.
