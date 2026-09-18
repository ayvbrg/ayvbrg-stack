---
name: plan-sync
description: Reconcile local plans with current delivery evidence and close verified outcomes or explicitly abandoned work.
---

# Reconcile delivery

Read [plan-spec](../plan-spec/SKILL.md), its session-ownership reference, selected plan folders, your own notes and inbox, and tracker. As the owning coordinator, reconcile delivery evidence, defaulting to open plans. Investigations with no change stay in drafts. Sync does not execute tickets or resume workers.

1. Inspect every recorded PR's identity and outcome:

   ```sh
   gh pr view "$PR_URL" --json url,state,headRefOid,baseRefOid,mergedAt,mergeCommit,reviewDecision,statusCheckRollup,body
   gh pr diff "$PR_URL" --name-only
   gh pr checks "$PR_URL"
   ```

   Read relevant diffs and review threads when acceptance depends on them, through the project's review-reading workflow. Match evidence to the settled behavior and delivered candidate.

2. Follow replacement PRs recorded in `progress.md`. Closed, unmerged PRs are not delivery or abandonment. Resolve stale links before closing and recheck proof invalidated by code, base, or environment changes.

3. Check the plan record's acceptance criteria, every existing ticket's acceptance evidence, and every Delivery gate. Direct records need no ticket graph; absence of tickets does not waive the record's acceptance checks. Required merges, rollout, product behavior, accounting, and customer communication each need their own evidence. Follow production-access rules for reads. Perform closure operations included in the same requested outcome; sync alone does not add deployment, refund, merge, or notification work.

4. If evidence is missing, retain the lifecycle state. Record the missing fact, owner, next action, and observation time in your notes or a message. While a worker is active, it remains the sole writer of ticket progress. A tracker saying "live" does not override stale implementation evidence.

5. Reconcile the recorded worker and any explicitly created subscription. A ready PR does not prove the worker has stopped. If its state is unknown, retain the assignment and keep the plan open. After execution has ended, record its end time and set the assignment launch state to `ended`, including for a separate worker. Record Resolution in `progress.md` with PRs or the requested local-only deliverable, checks, limitations, and gate evidence.

6. Move the whole plan folder, including map and tickets, to `done` with plan-spec's procedure. Explicit abandonment may move it to `discarded`, with a reason and replacement ID when applicable. A discarded prerequisite requires redesign of dependents.

7. Release the ended assignment's claim through the session contract. Refresh your notes and outside links using the after-write checks. Keep plan edits, code, commits, and publication status distinct.

Return what moved and exact outstanding actions. Close team-facing issues or send Slack replies when the request already includes those targets and channels. Otherwise leave them outstanding. Preserve worktrees and branches. No automatic commit occurs.
