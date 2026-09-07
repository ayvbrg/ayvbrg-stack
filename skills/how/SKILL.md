---
name: how
description: "Use when the user asks \"how does this work?\", \"walk me through this\", or \"are we sure?\", or a workflow needs to trace unfamiliar code, runtime flow, ownership, or change placement. Use why for design rationale."
disable-model-invocation: true
---

# How

Explain how a subsystem works at the level a senior engineer needs to change it safely.

## Step 1. Frame

State the question and scope. Resolve ambiguity from conversation context and proceed.

Choose the path:

- **Simple.** One module, utility, symbol, or narrow flow.
- **Complex.** A subsystem, cross-cutting feature, or flow spanning several owners.

Prefer the simple path. Add explorers only when that path cannot cover the system.

## Step 2. Explore

Read the delegate specifications in [Delegate roles](../ayvbrg-mode/references/delegates.md).

For a simple question, dispatch one read-only Heavy reasoning delegate with the [explainer prompt](references/explainer-prompt.md) in `direct` mode. Supply the question, scope, and known source pointers; set prior explorer findings to `none`. The delegate explores and explains in one pass.

For a complex question, split the system into two to four distinct angles. Start one read-only Cheap explorer per angle with the [explorer prompt](references/explorer-prompt.md). Each explorer returns components, traced flow, files read, and non-obvious behavior. Then dispatch one read-only Heavy reasoning delegate with the [explainer prompt](references/explainer-prompt.md) in `synthesis` mode. Supply the question, scope, source pointers, and every explorer finding.

Exploration is complete when the delegate can trace the path from input or trigger to output or effect without a missing hop.

## Step 3. Present

Adapt this structure to the question:

- **Overview.** What the subsystem owns.
- **Key concepts.** The types, services, and boundaries needed for the explanation.
- **Flow.** Trigger, data movement, decisions, side effects, and result.
- **Placement.** The files and owners a change would touch.
- **Gotchas.** Non-obvious behavior and sharp edges.

Cite files and symbols. Include code only when it shortens the explanation.

## Architectural critique

When the user asks for problems or improvements, finish the explanation first. The owning agent then assesses the relevant behavior using the [architectural critique rubric](references/critique-rubric.md). For an explicit review request that meets [Interrogate's activation boundary](../interrogate/SKILL.md#activation-boundary), run it with this rubric as an extra lens. Present the explanation before the assessment or review verdict.
