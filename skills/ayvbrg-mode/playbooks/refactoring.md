# Refactoring

**You own the contract. The structure changes; the behavior does not.** For "refactor", "rename", "extract", "inline", "dedupe", "restructure", "move this module", "tidy up this area". Distinct from Feature, which adds behavior, and Bug fix, which corrects it.

A refactor that smuggles in a behavior change loses its safety net. If the cleanup reveals a missing feature or a real bug, split it out and ship the structural change first against the pinned contract. A redesign is allowed, but name it and route to Feature. For large or cross-cutting structural work, run the **figure-it-out** skill. This playbook handles focused-to-medium changes.

1. Pin the behavior contract first. Run the **how** skill over the affected subsystem to learn the contract. Then write a characterization test, snapshot, or equivalence harness that captures current behavior before any structure moves. The harness makes "refactor" a checkable claim (**principle-prove-it-works**). If the area has no coverage, write the pin before touching structure. Type check and lint are not a pin.
2. Name the missing structure per **principle-type-system-discipline**. Boring code stays when the current shape is clear and local; a reshape must delete branches or invalid states.
3. Name the target shape. State what the module layout, types, and call graph should be if built today (**principle-foundational-thinking**, **principle-redesign-from-first-principles**). If the target crosses a function boundary, run the **architect** skill for parallel design exploration before the move.
4. Apply **principle-laziness-protocol** and **principle-minimize-reader-load**. Delete dead weight, collapse one-caller wrappers, and remove redundant validators before introducing the target shape. Revert speculative cleanup.
5. Move in behavior-preserving units that keep the pin green. For API reshapes, apply **principle-redesign-from-first-principles**. Inventory and migrate every caller, then delete the old path in the same wave. Use the Heavy reasoning role in `../references/delegates.md` with the file scope, moved names, and behavior contract. Review the diff.
6. Prove behavior on the real artifact per **principle-prove-it-works**. For larger reshapes, diff old and new output, replay a recorded baseline, or smoke-test the matching surface.
7. Confirm the change earns its place. The success measure is reduced reader load (**principle-minimize-reader-load**): fewer layers between question and answer, less hidden state, fewer indirections without a second consumer. If the diff does not lower reader load somewhere, revert it.
8. Rebase into small ordered commits that tell the story. Verify each commit before the next per **principle-prove-it-works**. Run **Opening a PR**.

**Reply:** the structure that changed, the pin you held it against, the equivalence proof, the reader-load delta, what shipped and what got reverted. No new behavior.
