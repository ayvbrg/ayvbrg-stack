---
name: principle-redesign-from-first-principles
description: "Use when a new requirement, migration, or internal API replacement changes an existing design's target shape, or repeated implementation friction calls for replacing the design rather than adding workarounds."
disable-model-invocation: true
---

# Redesign from first principles

Define the target as if the new requirement had existed on day one. Adapt the existing design to that target.

1. Read the affected design and inventory every caller, type, test, document, and example.
2. State the target module, interface, data shape, and call graph.
3. Remove unnecessary code before adding the new design.
4. Migrate every internal caller and delete the legacy API in the same wave.
5. Keep temporary breakage inside explicit, reversible phase boundaries.
6. Verify each unit and the final runtime path.

Compatibility adapters are exceptional. Use one only for a real external consumer, give it an owner and removal condition, and keep it out of the target architecture.

The finished change has one path. No aliases, parallel implementations, deprecated exports, or tests that protect only the retired design.
