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

   Read relevant diffs and review threads when acceptance depends on them, through the project's review-reading workflow. Match evidence to the approved behavior and delivered candidate.

2. Follow replacement PRs recorded in `progress.md`. Closed, unmerged PRs are not delivery or abandonment. Resolve stale links before closing and recheck proof invalidated by code, base, or environment changes.

3. Check every ticket's acceptance evidence and every Delivery gate. Required merges, rollout, product behavior, accounting, and customer communication each need their own evidence. Follow production-access rules for reads. Sync grants no deployment, refund, merge, or notification.

4. If evidence is missing, retain the lifecycle state. Record the missing fact, owner, next action, and observation time in your notes or a message. While a worker is active, it remains the sole writer of ticket progress. A tracker saying "live" does not override stale implementation evidence.

5. Reconcile the recorded worker and any explicitly created subscription. A ready PR does not prove the worker has stopped. If its state is unknown, retain the assignment and keep the plan open. After execution has ended, record Resolution in `progress.md` with PRs or the approved local-only deliverable, checks, limitations, and gate evidence.

6. Move the whole plan folder, including map and tickets, to `done` with plan-spec's procedure. Explicit abandonment may move it to `discarded`, with a reason and replacement ID when applicable. A discarded prerequisite requires redesign of dependents.

7. Release the ended assignment's claim through the session contract. Refresh your notes and outside links using the after-write checks. Keep plan edits, code, commits, and publication status distinct.

Return what moved and exact outstanding actions. Team-facing issue closure and Slack replies need their own grant. Preserve worktrees and branches. No automatic commit occurs.
