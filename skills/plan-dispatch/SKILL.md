---
name: plan-dispatch
description: Start or resume an approved local plan using isolated workers within its recorded grants.
---

# Dispatch approved work

Read [plan-spec](../plan-spec/SKILL.md), the selected folder's `plan.md`, tickets, any `progress.md`, coordinator notes, and tracker. Dispatch is execution only, after the gates below. Then run [ayvbrg-mode](../ayvbrg-mode/SKILL.md) and [delegate](../delegate/SKILL.md) through the skill-dispatch rule within the plan's grants.

1. Reconcile existing assignments before starting:

   ```sh
   git -C "$REPO_PATH" worktree list --porcelain
   git -C "$WORKTREE" status --short --branch
   git -C "$WORKTREE" rev-parse HEAD
   gh pr view "$PR_URL" --json state,headRefOid,baseRefOid,mergedAt,url
   ```

   Run only commands whose paths or URLs exist in the plan. Check live worker state through the available runner. Saved IDs do not prove a process is running.

2. Require a `next/` or `open/` plan, approved spec and ticket graph, `implement`, exact ticket verification commands, and satisfied dependency outcomes. Validate ticket IDs and blockers. Recheck blocked tickets; return one to `ready-for-agent` only when its blocker is resolved. Only ready tickets whose dependencies are done can start. Recheck source decisions and current user limits. Missing tickets require the human-approved `to-tickets` workflow, not an improvised breakdown. Keep blocked work in its folder with an owner and next action.

3. Follow project worktree rules. Give each writer exclusive files and an isolated checkout. Preserve dirty work and required environment symlinks. Do not repurpose another task's checkout.

4. Record an assignment and delivery gates, then move the whole folder from `next` to `open` using plan-spec's procedure before launch. Resume an existing open assignment instead of duplicating it. Record ticket owners and mark actual launches running; a failed launch is blocked, not running.

5. Give workers the current plan, assigned ticket, and tracker paths, repository instructions, exact base, owned files, dependency evidence, grants, and verification commands. Tell them they are not alone in the codebase. Parallelize independent tickets only after prerequisites hold. Workers return results to the coordinator without editing tracker files.

6. Accept returned work against the ticket's criteria, actual diff, and checks. Mark a ticket done only with evidence; otherwise record its blocker. Record tested head, relevant base, environment, results, and limitations. Close finished child agents. Recheck proof after relevant code, base, or environment changes.

7. Follow the project's commit and PR conventions within the recorded grants. Use its template, cross-repository links, rollout order, real verification, and actual model/app attribution. If `commit`, `push`, or `pr` is absent, stop before that action. Publishing does not grant merging, deployment, notification, or monitoring.

Update `progress.md`, ticket status, and notes with the result and next action. Verified branches and open PRs stay `open`. [Plan-sync](../plan-sync/SKILL.md) owns closure. No watcher or subscription starts automatically.
