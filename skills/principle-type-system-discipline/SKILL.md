---
name: principle-type-system-discipline
description: "Use when data shape or types should encode invariants."
---

# Type system discipline

Name the data shape before writing logic. Apply [Model the domain](../principle-model-the-domain/SKILL.md) to choose it, then use types to enforce its invariants.

In typed languages, use the compiler to enforce the model:

- Make illegal states unrepresentable with sum types or equivalent variants.
- Build valid values by construction instead of filtering a loose type.
- Brand primitives such as `UserId` and `OrderId`.
- Replace casts and unsafe assertions with validation or a stronger type.
- Match variants exhaustively.
- Derive types from authoritative schemas.
- Strengthen a type only where an operation would otherwise be partial.

The model is too loose when contradictory fields compile, primitives with different meanings interchange, or a new variant leaves existing matches valid.

For parsing external data into the model, apply [Boundary discipline](../principle-boundary-discipline/SKILL.md).
