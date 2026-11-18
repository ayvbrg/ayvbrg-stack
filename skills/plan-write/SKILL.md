---
name: plan-write
description: Write a settled draft's spec and tickets, then move its whole plan folder to next.
---

# Write a ready plan

1. **Read.** [Plan spec](../plan-spec/SKILL.md), the tracker, the selected draft's `plan.md`, its source material, progress, and relevant inbox messages. Set `PLAN_DIR` to the observed draft folder and run `rg --files --hidden "$PLAN_DIR" -g '*.md' | sort`.
2. **Check that the work is settled.** Scope, user-visible behavior, implementation decisions, tests, and dependencies each rest on the request, repository evidence, or a recorded decision. Resolve a reversible choice from evidence and record it as an agent decision. When a consequential product decision is still open, record the gap and write the settled independent work. The plan stays a draft, as does an investigation with no change.
3. **Write the spec.** Read [technical-writing](../technical-writing/SKILL.md) in full, then run [to-spec](../to-spec/SKILL.md) with `"$PLAN_DIR/spec.md"` as the destination. The spec has every section of to-spec's template as a top-level heading, in the template's order and at the template's depth, including the long numbered list of user stories. Plan-spec's additions (acceptance, delivery gate, verification commands) go in sections after them. The tracker supplies the local paths and status lines for this skill and the next. Both work from the recorded decisions, with no second interview.
4. **Write the tickets.** Run [to-tickets](../to-tickets/SKILL.md) on that spec and save each independently verifiable slice in `"$PLAN_DIR/tickets"`, one file per ticket, each with every field of to-tickets' local ticket template.
5. **Shape the prose.** Each file is one Diátaxis mode. Shaping rewrites sentences inside the template sections and keeps every section and list item.
   - A ticket is a how-to. Title it with a bare verb phrase and write each acceptance criterion as a result the implementer can observe.
   - `spec.md` is reference. State its decisions as facts, and link to the rationale and rejected alternatives in the `plan.md` Journal.
   - Name real commands, flags, modules, and glossary terms. Give the paths that verification and contracts need, and leave file-by-file design to the implementer.
   - Metadata lines such as `Blocked by:` and `Status:` keep their colons.
   - Apply [unslop](../unslop/SKILL.md) to `spec.md` and every ticket.
6. **Check the contract.** `rg -n '^## ' "$PLAN_DIR/spec.md"` lists Problem Statement, Solution, User Stories, Implementation Decisions, Testing Decisions, Out of Scope, and Further Notes, and each ticket has What to build, Blocked by, Status, and checkbox acceptance criteria. Also required: observable acceptance, exact verification commands with working directories, valid `Depends on` IDs in `plan.md`, and an explicit delivery gate. Multi-PR work also has `Delivery mode: multi-PR` and a `## Delivery phases` section in `spec.md` that assigns every ticket to one PR phase and records phase dependencies.
7. **Move to `next`.** Use plan-spec's move from `drafts/<slug-id>` to `next/<slug-id>`. Keep the original request in `plan.md`, add dated Journal links to the spec and tickets, and record engineering choices as agent choices. Update Current position, the index, and progress.
8. **Return** the ready folder, the spec path, the ticket frontier, and the remaining external dependencies. Writing ends here. Implementation is a separate request.
