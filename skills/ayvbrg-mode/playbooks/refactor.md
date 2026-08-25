### Refactor

**Behavior is preserved. If behavior changes, this is a Feature wearing a refactor's clothes.** Say so and switch playbooks.

1. Pin the behavior you are preserving. Name the checks that prove it, and run them before you touch anything. That output is the baseline the end state has to match.
2. Name the seam before you move anything. Call the Skill tool with `codebase-design`; it owns module interfaces, ownership, and testability. A whole-codebase pass looking for what is worth deepening calls the Skill tool with `improve-codebase-architecture`, which reports before it changes anything.
3. Apply **principle-laziness-protocol** to the plan itself. Delete before you extract. An abstraction with one caller, a config for a value that never changes, and a guard for an impossible state all go rather than move.
4. Read what you are about to change by calling the Skill tool with `why` when the current shape looks wrong. Code is often shaped by a reason the diff cannot show, and the third patch to the same area is the signal to run **principle-redesign-from-first-principles** instead of patching again.
5. Introducing a replacement API sends you to **principle-migrate-callers-then-delete-legacy-apis**. Migrate every caller and delete the old one in the same wave. A compatibility shim left behind is a second thing to maintain.
6. Delegate implementation on the `feature, refactoring` route from `docs/agents/models.md`. Move in units that each end in a green check, per **principle-sequence-verifiable-units**. One commit per unit. A refactor that only compiles at the end cannot be bisected or reverted.
7. Diff the baseline from step 1 against the end state. Identical output is the pass. Anything else is a behavior change you did not intend.
8. Call the Skill tool with `code-review` against the fixed point before you publish. Its Standards axis catches the smells a refactor is supposed to remove.
9. Run **Opening a PR**.

**Reply.** What moved, what you deleted, the behavior proof, and anything you noticed and deliberately left alone.
