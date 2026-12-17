---
name: plan-status
description: Report local plan states, blockers, PR waits, and the next action without changing the tracker.
---

# Report plan status

Read-only. Write no record and start no worker.

1. **Read** [plan-spec](../plan-spec/SKILL.md), the tracker, `.plans/README.md`, and the named plans, or every `plan.md` for a queue report, with their progress and the open lines of each `inbox.md`.
2. **Check live state.** Where a PR's state matters, run `gh pr view "$URL" --json state,mergedAt,url` and report it over an older note.
3. **Report by state:** drafts needing decisions, next plans ready or blocked, open work with its worker and PR status, and plans finished in the past week. Name who or what each wait is on, quote the evidence and next action, and flag an index that disagrees with the folders.
