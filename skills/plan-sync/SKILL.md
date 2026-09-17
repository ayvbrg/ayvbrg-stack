---
name: plan-sync
description: Reconcile local plans with current delivery evidence and close verified outcomes or explicitly abandoned work.
---

# Reconcile delivery

Read [plan-spec](../plan-spec/SKILL.md), selected plans, notes, and tracker. Reconcile the requested scope, defaulting to open plans.

1. Inspect every recorded PR's identity and outcome:

   ```sh
   gh pr view "$PR_URL" --json url,state,headRefOid,baseRefOid,mergedAt,mergeCommit,reviewDecision,statusCheckRollup,body
   gh pr diff "$PR_URL" --name-only
   gh pr checks "$PR_URL"
   ```

   Read relevant diffs and review threads when acceptance depends on them, through the project's review-reading workflow. Match evidence to the approved behavior and delivered candidate.

2. Follow replacement PRs recorded in Progress. Closed, unmerged PRs are not delivery or abandonment. Resolve stale links before closing and recheck proof invalidated by code, base, or environment changes.

3. Check every Delivery gate. Required merges, rollout, product behavior, accounting, and customer communication each need their own evidence. Follow production-access rules for reads. Sync grants no deployment, refund, merge, or notification.

4. If evidence is missing, retain the lifecycle state. Record the missing fact, owner, next action, and observation time. A tracker saying "live" does not override stale implementation evidence.

5. Write Resolution for completed work with PRs or the approved local-only deliverable, checks, limitations, and gate evidence. Reconcile worker shutdown and any explicitly created subscription. If one cannot be stopped, report it and keep the plan open.

6. Move to `done` with plan-spec's move procedure. Explicit abandonment may move to `discarded`, with a reason and replacement ID when applicable. A discarded prerequisite requires redesign of dependents.

7. Refresh the index and notes using the after-write checks. Keep plan edits, code, commits, and publication status distinct.

Return what moved and exact outstanding actions. Team-facing issue closure and Slack replies need their own grant. Preserve worktrees and branches. No automatic commit occurs.
