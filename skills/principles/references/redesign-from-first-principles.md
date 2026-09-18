# Redesign from first principles

Define the target as if the new requirement had existed on day one. Adapt the existing design to that target.

1. Read the affected design and inventory every caller, type, test, document, and example.
2. State the target module, interface, data shape, and call graph.
3. Apply [Subtract before you add](subtract-before-you-add.md) before building the new design.
4. Apply [Migrate callers then delete legacy APIs](migrate-callers-then-delete-legacy-apis.md) in the same wave.
5. Apply [Outcome-oriented execution](outcome-oriented-execution.md) to planned temporary breakage inside reversible phase boundaries.
6. Verify each unit and the final runtime path.

The finished internal change has one path. The migration reference owns external compatibility exceptions and their removal conditions.
