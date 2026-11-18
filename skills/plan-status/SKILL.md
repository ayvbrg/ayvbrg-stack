---
name: plan-status
description: Report local plan states, blockers, PR waits, and the next action without changing the tracker.
---

# Report plan status

Read-only: this skill writes no record and starts no worker.

1. **Read.** [Plan spec](../plan-spec/SKILL.md), `docs/agents/issue-tracker.md`, `.plans/README.md`, and the plans the user named, or every plan for a queue report, from `rg --files --hidden .plans/drafts .plans/next .plans/open .plans/done .plans/discarded -g 'plan.md' | sort`, with their progress and relevant inbox messages. `Main session` names a plan's current writer. An old `Owner` link is history. For one plan, list its spec and tickets with `rg --files --hidden "$PLAN_DIR" -g '*.md' | sort`.
2. **Check live state.** Where a PR's current state matters, run `gh pr view "$URL" --json state,mergedAt,url` and report that over an old note.
3. **Report by state.** Drafts needing decisions, next plans ready or blocked by dependencies, open work with its worker and PR status, and plans done or discarded in the past week. Name the person, system, or paired repository behind each recorded wait. Quote the evidence and the next action from the plan. Report an index that differs from the plan folders as a discrepancy.
