---
name: plan-status
description: Report local plan lifecycle, decision blockers, workers, and recorded PR status without changing files or starting work.
---

# Report current work

Read [plan-spec](../plan-spec/SKILL.md), notes, and requested plans. This operation is read-only, including setup.

1. Discover actual files:

   ```sh
   rg --files --hidden --no-ignore .scratch -g '*.md' | sort
   ```

   A missing tracker or layout is missing setup, not an empty healthy queue.

2. Read selected plans in full. Report duplicate IDs, missing dependencies, cycles, and index drift. Do not repair them during status.

3. Inspect recorded PRs in scope:

   ```sh
   gh pr view "$PR_URL" --json url,state,isDraft,headRefOid,baseRefOid,mergedAt,reviewDecision,statusCheckRollup
   gh pr checks "$PR_URL"
   ```

   Inspect failed command output; it may represent pending or failing checks. Separate required CI from advisory bots. When failure logs are needed, use an observed run ID with `gh run view "$RUN_ID" -R "$REPO" --log-failed`.

4. Check live worker state through the available runner. For recorded worktrees, run `git -C "$WORKTREE" status --short --branch` and `git -C "$WORKTREE" rev-parse HEAD`. Unavailable workers, GitHub access, or environments are unknown, not green.

5. Group results by awaiting a decision, ready next, running, blocked, review or merge, and delivery follow-up. Each item names the plan, observation time, evidence, blocker owner, and next action. Identify drafts ready for spec synthesis without promoting them.

Keep source-channel replies separate. Do not move files, update notes, fix CI, dispatch workers, notify people, or schedule another check. Watching and fixing need their own grant and workflow.
