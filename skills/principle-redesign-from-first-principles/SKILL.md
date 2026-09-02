---
name: principle-redesign-from-first-principles
description: "Apply when integrating a new requirement, migration, or internal API replacement into an existing design."
disable-model-invocation: true
---

# Redesign From First Principles

Define the target as if the new requirement had existed on day one. Converge on that shape instead of bolting it onto the current design.

1. Read the affected design and inventory every caller, type, test, document, and example.
2. State the target module, interface, data shape, and call graph.
3. Remove dead weight before construction.
4. Migrate every internal caller and delete the legacy API in the same wave.
5. Keep temporary breakage inside explicit, reversible phase boundaries.
6. Verify each unit and the final runtime path.

Compatibility adapters are exceptional. Use one only for a real external consumer, give it an owner and removal condition, and keep it out of the target architecture.

The finished change has one path. No aliases, parallel implementations, deprecated exports, or tests that protect only the retired design.
