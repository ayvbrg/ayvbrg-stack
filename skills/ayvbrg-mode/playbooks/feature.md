### Feature

**You own the design. Plan, review, verify.** Delegate the implementation and stay in the lead.

1. Call the Skill tool with `how` over the affected subsystem. You cannot design against code you have not traced.
2. Name the data shape and its organizing structure before any logic, per **principle-model-the-domain**. Call the Skill tool with `domain-modeling`; it owns the terminology, the CONTEXT.md files, and the ADRs when the area has none. A state machine over scattered booleans. A table or registry over a branch cascade. A typed model over a shape assumption repeated across files.
3. Call the Skill tool with `architect` for parallel design exploration when the change crosses a function boundary. It calls the Skill tool with `arena`. Skipping stays in the list as `architect skipped: <reason>`, so the design decision never folds silently into the implementation.
4. Write the throughput checkpoint as four todo items. A dimension that genuinely does not apply keeps its item with `n/a: <reason>`.
   - **Blocking first steps.** What gates run before any fan-out.
   - **Independent workstreams.** Disjoint files, services, or layers parallelize. Shared writes serialize.
   - **Shared mutable state.** Default to splitting the target, per **principle-separate-before-serializing-shared-state**. Serialize only for a real invariant.
   - **Smallest safe decomposition.** If one worker is best, name why.
5. Delegate the code on the `feature, refactoring` route from `docs/agents/models.md`. Give it a specific scope: file paths, the data shape from step 2, and the success criteria. Review the diff yourself. This holds even when the change is small, and **principle-laziness-protocol** does not override it, because the gain is review separation rather than lines saved. A delegate that cannot spawn its own workers satisfies this by owning the diff with the same review separation.
6. Verify on the surface a user touches, per **principle-prove-it-works**. "It compiles" and "the unit test passes" are proxies. Run the feature.
7. Rebase into small ordered commits, each ending in a check, per **principle-sequence-verifiable-units**. Stack follow-ups rather than widening this change.
8. Run **Opening a PR**.

Code-coupled work goes to a single owner with the checkpoint inline, and that owner fans out internally after the blocking phase. Parent-level fan-out is for slices that produce independent artifacts.

**Reply.** What you built, what you chose and why, and the decisions still open. Tables for design alternatives.
