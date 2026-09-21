---
name: principle-redesign-from-first-principles
description: "Use when a new requirement, migration, or internal API replacement changes the target shape."
---

# Redesign from first principles

Define the target as if the new requirement had existed on day one. Adapt the existing design to that target.

1. Read the affected design and inventory every caller, type, test, document, and example.
2. State the target module, interface, data shape, and call graph.
3. Apply [Subtract before you add](../principle-subtract-before-you-add/SKILL.md) before building the new design.
4. Apply [Migrate callers then delete legacy APIs](../principle-migrate-callers-then-delete-legacy-apis/SKILL.md) in the same wave.
5. Apply [Outcome-oriented execution](../principle-outcome-oriented-execution/SKILL.md) to planned temporary breakage inside reversible phase boundaries.
6. Verify each unit and the final runtime path.

The finished internal change has one path. The migration skill owns external compatibility exceptions and their removal conditions.
