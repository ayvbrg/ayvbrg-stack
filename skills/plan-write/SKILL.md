---
name: plan-write
description: Use when a request or active planning workflow needs to write a settled draft as a spec and move its folder to next through to-spec.
---

# Write a settled plan

Read [plan-spec](../plan-spec/SKILL.md) and the selected project tracker first. Run for an explicit plan-writing request or as the plan-writing step of a broader requested workflow. A discussion ending by itself does not invoke it. This skill owns promotion; [to-spec](../to-spec/SKILL.md) owns the spec format and synthesis.

1. Resolve the selected draft by ID. Set `PLAN` to its observed absolute directory. List its files with `rg --files --hidden --no-ignore "$PLAN" -g '*.md' | sort`, then read `plan.md`, any map and decisions, and the available human answers.

2. Require a settled change: scope, behaviour, implementation decisions, and test boundaries supported by the request, existing decisions, repository evidence, or established conventions. Check unresolved questions, decision dependencies, and the map's Not yet specified section. Settle routine engineering choices and record their basis. Ask only when consequential intent remains unknowable; if so, leave the folder in `drafts/`. An investigation that found no change stays there too. Run Wayfinder or grilling only when the caller requested that output.

3. Run `to-spec` through the skill-dispatch rule with the settled context, tracker, and `"$PLAN/plan.md"` as the destination. Use its complete template without substituting a separate plan template. Preserve frontmatter, original request, capture observations, and source links; Further Notes holds evidence and relative map links. Reuse existing testing decisions. If synthesis exposes a consequential product decision that evidence cannot settle, retain the draft and ask for that information. Settle routine implementation and test choices yourself.

4. Read the result against the settled decisions. Require the full spec, valid plan dependencies, observable testing decisions, and accurate provenance for the request and decisions. Record agent-settled engineering choices separately. A material change requires another decision pass and invalidates affected tickets; it does not create an approval ritual.

5. As the plan's owning coordinator, move the entire draft directory to `docs/plans/next/<id>/` using plan-spec's collision-checked move procedure. Refresh your notes and outside links. An already matching `next/` plan is a no-op; this skill does not pull active or completed plans backwards.

For a spec-only request, return the spec path and any remaining ticket work, then stop. [To-tickets](../to-tickets/SKILL.md) separately creates vertical slices and saves linked ticket files. When a broader planning workflow called this skill, return the spec to that caller so it can finish the requested ticket graph. Planning does not start implementation, publication, or monitoring.
