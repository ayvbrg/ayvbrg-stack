---
name: plan-write
description: Use when the human asks to write a settled draft as a spec and move its folder to next through to-spec.
---

# Write a settled plan

Read [plan-spec](../plan-spec/SKILL.md) and the selected project tracker first. Run when the human asks to write the plan, not automatically when a discussion ends. This skill owns promotion; [to-spec](../to-spec/SKILL.md) owns the spec format and synthesis.

1. Resolve the selected draft by ID. Set `PLAN` to its observed absolute directory. List its files with `rg --files --hidden --no-ignore "$PLAN" -g '*.md' | sort`, then read `plan.md`, any map and decisions, and the available human answers.

2. Require a settled change: scope, behaviour, implementation decisions, and test boundaries confirmed by the human. Check unresolved questions, decision dependencies, and the map's Not yet specified section. Research findings and agent recommendations are not human decisions. If anything remains unsettled, report it and leave the folder in `drafts/`. An investigation that found no change stays there too. Do not launch Wayfinder or grilling; the human chooses that session.

3. Run `to-spec` through the skill-dispatch rule with the settled context, tracker, and `"$PLAN/plan.md"` as the destination. Use its complete template without substituting a separate plan template. Preserve frontmatter, original request, capture observations, and source links; Further Notes holds evidence and relative map links. Reuse agreed testing decisions rather than inventing new ones. If synthesis exposes a new decision, stop for the human and retain the draft.

4. Read the result against the agreed decisions. Require the full spec, valid plan dependencies, observable testing decisions, and recorded approval with real author, time, and source. Reuse explicit approval of the settled decisions when it covers the result. A materially changed spec requires renewed approval.

5. As the plan's owning coordinator, move the entire draft directory to `docs/plans/next/<id>/` using plan-spec's collision-checked move procedure. Refresh your notes and outside links. An already matching `next/` plan is a no-op; this skill does not pull active or completed plans backwards.

Return the spec path and any remaining ticket-breakdown work, then stop. [To-tickets](../to-tickets/SKILL.md) separately proposes vertical slices, obtains approval, and saves linked ticket files. Neither writing nor approving the spec starts tickets, implementation, publication, or monitoring.
