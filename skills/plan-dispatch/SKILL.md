---
name: plan-dispatch
description: Start or resume an approved local plan using isolated workers within its recorded grants.
---

# Dispatch approved work

Read [plan-spec](../plan-spec/SKILL.md), the selected plan, coordinator notes, and tracker. Run [ayvbrg-mode](../ayvbrg-mode/SKILL.md) and [delegate](../delegate/SKILL.md) through the skill-dispatch rule. This plan's grants and stopping point constrain their workflows.

1. Reconcile existing assignments before starting:

   ```sh
   git -C "$REPO_PATH" worktree list --porcelain
   git -C "$WORKTREE" status --short --branch
   git -C "$WORKTREE" rev-parse HEAD
   gh pr view "$PR_URL" --json state,headRefOid,baseRefOid,mergedAt,url
   ```

   Run only commands whose paths or URLs exist in the plan. Check live worker state through the available runner. Saved IDs do not prove a process is running.

2. Require executable scope, approval, `implement`, and satisfied dependency outcomes. Recheck current user limits. Keep blocked work in its folder with an owner and next action. Establish one coordinator before replacing uncertain ownership.

3. Follow project worktree rules. Give each writer exclusive files and an isolated checkout. Preserve dirty work and required environment symlinks. Do not repurpose another task's checkout.

4. Record an assignment and move `next` to `open` before launch. Resume an existing open assignment instead of duplicating it. Delegate owns runner and model selection. A failed launch remains recorded as failed, not running.

5. Give workers the plan and tracker paths, repository instructions, exact base, owned files, dependency evidence, grants, and verification commands. Tell them they are not alone in the codebase. Parallelize independent work only after prerequisites hold. Workers return results to the coordinator without editing shared plan files.

6. Accept returned work against the actual diff and checks. Record tested head, relevant base, environment, results, and limitations. Close finished child agents through the runner's lifecycle tool. Recheck proof after a relevant code, base, or environment change.

7. Follow the project's commit and PR conventions within the recorded grants. Use its template, cross-repository links, rollout order, real verification, and actual model/app attribution. If `commit`, `push`, or `pr` is absent, stop before that action. Publishing does not grant merging, deployment, notification, or monitoring.

Update Progress and notes with the result and next action. Verified branches and open PRs stay `open`. [Plan-sync](../plan-sync/SKILL.md) owns closure. No watcher or subscription starts automatically.
