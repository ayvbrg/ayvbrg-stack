---
disable-model-invocation: true
name: to-spec
description: Synthesize the conversation and repository evidence into an actionable specification in the configured tracker.
---

# Write a specification

Use what the conversation and codebase establish. Choose routine implementation and testing details yourself. Record a reversible assumption rather than starting another interview. Preserve a checkpoint only when the user requested one.

Read the workspace tracker when present. Use the caller's destination, otherwise the selected plan's `spec.md`. If local planning is needed but absent, run [Plan init](../plan-init/SKILL.md). A tracker setup interview is not a prerequisite.

1. Inspect the affected code, domain glossary, and relevant ADRs. Reuse existing knowledge from the active task.
2. Choose the highest useful test seams. Prefer existing seams and record the choice. Resolve an empirical question with a bounded experiment when needed.
3. Write the specification using the sections below. Distinguish decisions from unresolved product questions. A blocked decision does not prevent writing the settled parts.
4. Save it to the configured tracker and link it from the work record. Use `Status: ready-for-agent` when the acceptance criteria are actionable. Report the result and remaining uncertainty. Writing a spec does not start implementation unless the caller already requested implementation.

## Specification sections

- **Problem statement.** The user's problem and its current consequence.
- **Solution.** The intended observable behavior.
- **User stories.** The distinct actors and outcomes the change must support. Cover real branches without padding the list with synonyms.
- **Implementation decisions.** Modules, interfaces, schema, and contracts needed to implement the solution. Include a short prototype-derived type or state machine when it states a decision more precisely than prose.
- **Testing decisions.** Observable behaviors, existing seams, regression cases, and relevant prior tests.
- **Acceptance and verification.** Checkable completion criteria, exact commands, working directories, and expected outcomes. File paths belong here when required to run a check or identify an affected contract.
- **Delivery.** The stopping point from the request. Multi-PR work includes `Delivery mode: multi-PR` and a `## Delivery phases` section with phase dependencies, ticket IDs, branch bases, and checks.
- **Out of scope.** Boundaries that materially affect implementation.
- **Open questions.** Only consequential unresolved choices, with available evidence and the next action.

Avoid speculative file-by-file designs. Keep executable verification precise. [Plan spec](../plan-spec/SKILL.md) owns the local record contract.
