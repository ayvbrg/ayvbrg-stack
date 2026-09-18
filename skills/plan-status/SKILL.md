---
name: plan-status
description: Report local plan lifecycle, decision blockers, workers, and recorded PR status without changing files or starting work.
---

# Report current work

Read [plan-spec](../plan-spec/SKILL.md), its session-ownership reference, your own notes and inbox, and requested plan folders. This operation is read-only, including setup and inbox acknowledgment.

1. Discover actual files:

   ```sh
   rg --files --hidden --no-ignore docs/plans -g '*.md' | sort
   ```

   A missing tracker or layout is missing setup, not an empty healthy queue.

2. Read each selected `plan.md`, its `progress.md` when present, tickets, and map through the tracker contract. Report decision frontiers, ticket states, and plan lifecycle separately. Use the recorded execution route: a direct record does not require a spec or tickets, so report their absence as a blocker only when the requested planning or dispatch route requires them. Report duplicate IDs, missing dependencies, cycles, and broken links. Do not repair them during status.

3. Inspect recorded PRs in scope:

   ```sh
   gh pr view "$PR_URL" --json url,state,isDraft,headRefOid,baseRefOid,mergedAt,reviewDecision,statusCheckRollup
   gh pr checks "$PR_URL"
   ```

   Inspect failed command output; it may represent pending or failing checks. Separate required CI from advisory bots. When failure logs are needed, use an observed run ID with `gh run view "$RUN_ID" -R "$REPO" --log-failed`.

4. For your recorded Codex workers, use `wait_threads` with `timeoutMs: 0` and the recorded host, thread ID, and cursor. A queued client ID is not a thread ID. Other coordinators' reports remain dated evidence; use their inboxes in a separate write request when newer evidence is needed. For recorded worktrees, run `git -C "$WORKTREE" status --short --branch` and `git -C "$WORKTREE" rev-parse HEAD`. Unavailable workers, GitHub access, or environments are unknown, not green.

5. Group results by drafts, next, open, done, and discarded. Distinguish investigations with no change, unanswered decisions, missing ticket breakdowns, running tickets, blockers, and delivery waits. Each item names the plan, observation time, evidence, blocker owner, and next action. Mention settled drafts as candidates for human-invoked `plan-write`, without promoting them.

Keep source-channel replies separate. Do not move files, update notes, fix CI, dispatch workers, notify people, or schedule another check. A status request is read-only; watching and fixing require a request whose outcome includes that work.
