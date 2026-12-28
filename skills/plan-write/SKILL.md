---
name: plan-write
description: Write a settled draft's spec and tickets when several implementers will share the work, or when the user asks for a spec.
---

# Write a spec and tickets

Work for one implementer needs no spec. Its `plan.md` is the brief, so report that the plan can be dispatched as it is, unless the user asked for a spec.

1. **Read** [plan-spec](../plan-spec/SKILL.md), the tracker, and the draft's `plan.md`, sources, progress, and `inbox.md`.
2. **Check that it is settled.** Scope, behavior, implementation, tests, and dependencies each rest on the request, the repository, or a recorded decision. Settle a reversible choice from evidence and journal it as an agent choice. While a consequential product decision is open, record the gap in Current position and stop.
3. **Write the spec.** Read [technical-writing](../technical-writing/SKILL.md), then run [to-spec](../to-spec/SKILL.md) into `"$PLAN_DIR/spec.md"`. Every template section is a top-level heading, in order, and plan-spec's additions follow them. Work from the recorded decisions, with no second interview.
4. **Write the tickets.** Run [to-tickets](../to-tickets/SKILL.md) into `"$PLAN_DIR/tickets"`, one file per independently verifiable slice, with every template field.
5. **Shape the prose.** A ticket is a how-to, with a verb-phrase title and acceptance criteria the implementer can observe. `spec.md` is reference that states decisions as facts and links their rationale in the Journal. Name real commands, modules, and glossary terms, and leave file-by-file design to the implementer. Apply [unslop](../unslop/SKILL.md) to every file.
6. **Check the contract.** `rg -n '^## ' "$PLAN_DIR/spec.md"` lists Problem Statement, Solution, User Stories, Implementation Decisions, Testing Decisions, Verification, Out of Scope, and Further Notes. Each ticket has What to build, Blocked by, Status, and checkbox acceptance, with a box for each verification check its code reaches. The spec has acceptance, verification commands with working directories, and a delivery gate, and every `Depends on` ID exists.
7. **Record.** Set `Spec: spec.md`, journal links to the spec and tickets, and say in Current position that the plan is ready to dispatch. The folder stays in its state.
8. **Return** the folder, the spec path, the ticket frontier, and external dependencies. Implementation is a separate request.
