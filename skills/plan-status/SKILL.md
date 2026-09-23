---
name: plan-status
description: Report local plan states, blockers, PR waits, and the next action without changing the tracker.
---

# Report plan status

The coordinator and inbox `workspace.md` files are TOCs. Follow each selected plan's `Owner` link for the responsible session's record and read messages addressed to it when relevant.

Read [plan-spec](../plan-spec/SKILL.md) and `docs/agents/issue-tracker.md`. Run `rg --files --hidden .plans/drafts .plans/next .plans/open .plans/done .plans/discarded -g 'plan.md' | sort` and read the selected plans, `.plans/README.md`, and coordinator note. Use `gh pr view "$URL" --json state,mergedAt,url` for a recorded PR URL when its current state matters; do not infer status from an old note. For a specific plan, inspect its map, `spec.md` when present, and tickets with `rg --files --hidden "$PLAN_DIR" -g '*.md' | sort`.

Report by state: drafts needing decisions, next plans ready or blocked by dependencies, open work with worker and PR status, and recently done or discarded plans. Name the real person, system, or paired repository behind a wait when recorded. Quote the evidence and next action from the plan. If the index differs from plan folders, report the discrepancy without repairing it. This skill is read-only and starts no worker.
