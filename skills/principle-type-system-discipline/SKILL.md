---
name: principle-type-system-discipline
description: "Apply when data shape or types should encode invariants."
disable-model-invocation: true
---

# Type System Discipline

Choose a data structure that matches the domain before writing its logic. Scattered booleans, repeated shape assumptions, and branching across files signal a missing model.

Reach for:

- a state machine for lifecycle transitions
- a map, registry, table, or discriminated union for distributed branching
- a reducer or command model for state mutations
- a queue, cache, index, graph, tree, or normalized collection when access patterns demand it
- one module that owns a body of domain knowledge and its invariants

Prefer boring local code when a structure would add indirection without deleting branches, duplicated rules, invalid states, or lifecycle risk.

In typed languages, use the compiler to enforce the model:

- Make illegal states unrepresentable with sum types or equivalent variants.
- Build valid values by construction instead of filtering a loose type.
- Brand primitives such as `UserId` and `OrderId`.
- Parse external data into the model at system boundaries.
- Replace casts and unsafe assertions with validation or a stronger type.
- Match variants exhaustively.
- Derive types from authoritative schemas.
- Strengthen a type only where an operation would otherwise be partial.

The model is too loose when contradictory fields compile, primitives with different meanings interchange, or a new variant leaves existing matches valid.
