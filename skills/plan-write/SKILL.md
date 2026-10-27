---
name: plan-write
description: Write a settled draft's spec and tickets, then move its whole plan folder to next.
---

# Write a ready plan

Read [plan-spec](../plan-spec/SKILL.md), the project tracker, selected draft `plan.md`, linked map, source material, progress, and relevant inbox messages. Run `rg --files --hidden "$PLAN_DIR" -g '*.md' | sort` after setting `PLAN_DIR` to the observed draft folder.

Check that scope, user-visible behavior, implementation decisions, tests, and dependencies are settled by the request, repository evidence, or recorded decisions. Resolve reversible choices from evidence and record them as agent decisions. If a consequential product decision genuinely prevents an actionable spec, record that gap and continue settled independent work. An investigation with no change also stays a draft.

Read [technical-writing](../technical-writing/SKILL.md) in full. Then run [to-spec](../to-spec/SKILL.md) with `"$PLAN_DIR/spec.md"` as the configured local tracker destination. Then run [to-tickets](../to-tickets/SKILL.md) on that spec and save one or more independently verifiable slices in `"$PLAN_DIR/tickets"`. Preserve the original request in `plan.md` and add dated links to the new spec and tickets. The tracker document supplies the local paths and status mapping for both Matt skills.

Both skills use the recorded decisions and publish their output without a second interview. Technical-writing governs the prose they produce. Each file is one Diátaxis mode. A ticket is a how-to. Title it with a bare verb phrase and write each acceptance criterion as a result the implementer can observe. `spec.md` is reference. State its decisions as facts. Put rationale and rejected alternatives in the `plan.md` Journal and link to them from the spec. Name real commands, flags, modules, and glossary terms. Include paths needed for executable verification and concrete contracts; avoid speculative file-by-file designs. Metadata lines such as `Blocked by:` and `Status:` keep their colons. After both skills finish, apply [unslop](../unslop/SKILL.md) to `spec.md` and every ticket.

Require observable acceptance, exact verification commands and working directories in `spec.md` or tickets, valid `Depends on` IDs in `plan.md`, and an explicit delivery gate. For multi-PR work, require `Delivery mode: multi-PR` and a `## Delivery phases` section in `spec.md` that assigns every ticket to one PR phase and records phase dependencies before moving the folder. Record engineering choices as agent choices, not user approvals. When ready, use plan-spec's collision-checked move from `drafts/<slug-id>` to `next/<slug-id>`. Update the plan's Current position, Journal, index, and progress. Return the ready folder, spec path, ticket frontier, and remaining external dependencies. Writing does not start implementation.
