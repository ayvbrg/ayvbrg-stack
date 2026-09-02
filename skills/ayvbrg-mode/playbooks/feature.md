# Feature

**You own the design. Plan, review, verify.** Delegate implementation; stay in the lead.

1. Run the **how** skill over the affected subsystem.
2. Run the **architect** skill for parallel design exploration. Skipping stays as `architect skipped: <reason>`; do not fold the design decision silently into implementation.
3. Write the throughput checkpoint as four todo items. A dimension that genuinely does not apply (single file, no fan-out) keeps its item with `n/a: <reason>` rather than being dropped:
   - **Blocking first steps.** Gates run before fan-out.
   - **Independent workstreams.** Disjoint files, services, or layers parallelize. Shared writes serialize.
   - **Shared mutable state.** Default to splitting the target (the **separate-before-serializing-shared-state** principle skill). Serialize only for real invariants.
   - **Smallest safe decomposition.** If one worker is best, name why.
4. Use the Heavy reasoning role in `../references/delegates.md`. Give it the file scope, success criteria, and a named data shape per **principle-type-system-discipline**. Review its diff. When several implementation shapes are valid, run the **arena** skill; review separation is mandatory, and **principle-laziness-protocol** does not override it. A delegate forbidden to spawn agents owns the diff directly. Preserve shared primitives across every consumer and verify each one.
5. Verify on the matching surface. "Inconclusive" or wrong-surface is not a pass; flag it.
6. Rebase into small, ordered commits; stack follow-ups.
   Apply **principle-prove-it-works** to each small unit before the next.
7. If the design is contested, run the **interrogate** skill before shipping.
8. Run **Opening a PR**.

Code-coupled work (one feature, one migration) goes to a single owner with the checkpoint inline; that owner fans out internally after the blocking phase. Parent-level fan-out is for slices that produce independent artifacts (audits, cross-subsystem investigations, competing experiments). Rewrite the checkpoint at phase boundaries; spawn a fresh owner rather than chaining interrupts.

**Reply:** what you built, what you chose and why, open decisions. Tables for design alternatives.
