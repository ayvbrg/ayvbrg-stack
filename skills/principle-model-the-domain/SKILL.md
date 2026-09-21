---
name: principle-model-the-domain
description: "Use when stateful logic or repeated branching exposes a missing domain structure."
---

# Model the domain

Choose a data structure that matches the domain before writing logic. Scattered booleans, repeated shape assumptions, and branching across files signal a missing model.

Define core types early, trace every access pattern, and choose structures that match the dominant paths. Consider:

- A state machine for lifecycle transitions.
- A typed object for values that share an invariant.
- A map, registry, table, or discriminated union for distributed branching.
- A reducer or command model for state mutations.
- A queue, cache, index, graph, tree, or normalized collection when access patterns demand it.
- A module that owns one body of domain knowledge. Execution phases such as load, validate, and save do not by themselves define ownership.

Prefer straightforward local code when a structure would add indirection without removing branches, duplicated rules, invalid states, or lifecycle risk. Three similar statements can be clearer than a premature abstraction.

Follow [Type system discipline](../principle-type-system-discipline/SKILL.md) to enforce the chosen invariants in typed code.
