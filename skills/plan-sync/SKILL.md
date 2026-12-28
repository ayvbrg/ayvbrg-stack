---
name: plan-sync
description: Report the status of local plans, or reconcile open plans with PRs, CI, reviews, rollout evidence, and declared delivery gates.
---

# Report or reconcile plans

## Report status

A status question is read-only. Write no record and start no worker.

1. **Read** [plan-spec](../plan-spec/SKILL.md), the tracker, and the named plans, or every live plan for a queue report, with their progress and the open lines of each `inbox.md`.
2. **Check live state.** Where a PR's state matters, run `gh pr view "$URL" --json state,mergedAt,url` and report it over an older note.
3. **Report** drafts that need a decision, drafts ready to dispatch, open work with its worker and PR status, and plans finished in the past week. Name who or what each wait is on, and quote the evidence and next action.

## Reconcile delivery

1. **Read** [plan-spec](../plan-spec/SKILL.md), the tracker, and each open plan with its spec, tickets, progress, and the open lines of its `inbox.md`.
2. **Gather evidence.** For each PR, run `gh pr view "$URL" --json state,mergedAt,headRefOid,url` and `gh pr checks "$URL"`. Read worker results and rollout evidence. Recheck every carried blocker against newer evidence. Report what this host cannot reach separately from a check nobody ran.
3. **Judge** against the spec's acceptance and delivery gate, otherwise the gate in Delivery. A PR, a green check, or a merge proves only its own gate.
4. **Record.** Claim the plan per [Main thread and resumption](../plan-spec/SKILL.md#main-thread-and-resumption) and update Current position, Journal, and Delivery with the PR state, revision, checks, review, blockers, and next action.
5. **Keep waiting work open.** Send its worker a bounded follow-up, or append a line to the `inbox.md` of a plan another main thread owns. A message outside this workspace needs the user's authorization.
6. **Close** on the first case that applies.
   - The gate has evidence: write Resolution with the PRs, tested revisions, commands and results, and follow-ups, then move the plan to `done`.
   - The user accepts the work and directs closure: record the acceptance, its scope, and the criteria left unverified in Resolution, then move to `done`.
   - The work is abandoned: record why and move to `discarded`.
7. **Return** what changed and what still waits.
