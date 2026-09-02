---
name: how
description: "Explain code architecture, runtime flow, ownership, and placement. Use why for rationale."
disable-model-invocation: true
---

# How

Explain how a subsystem works at the level a senior engineer needs to change it safely.

## Step 1. Frame

State the question and scope. Resolve ambiguity from conversation context and proceed.

Choose the path:

- **Simple.** One module, utility, symbol, or narrow flow.
- **Complex.** A subsystem, cross-cutting feature, or flow spanning several owners.

Lean simple. Add explorers only when the direct path cannot cover the system.

## Step 2. Explore

Read delegate specifications from `../ayvbrg-mode/references/delegates.md`.

For a simple question, dispatch one read-only Heavy reasoning delegate with `references/explainer-prompt.md`. It explores and explains in one pass.

For a complex question, split the system into two to four distinct angles. Start one read-only Cheap explorer per angle with `references/explorer-prompt.md`. Each returns components, traced flow, files read, and non-obvious behavior. Then dispatch one read-only Heavy reasoning delegate with every finding and `references/explainer-prompt.md`.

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

When the user asks for problems or improvements, finish the explanation first. Then run the **interrogate** skill. Pass `references/critique-rubric.md` as an extra lens alongside Interrogate's standard review lenses. Present the explanation before the verdict.
