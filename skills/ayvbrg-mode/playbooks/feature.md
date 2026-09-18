# Feature

**You own the design. Plan, review, verify.** Delegate implementation; stay in the lead.

Start from the user's feature request. The user does not need to supply a spec or ticket graph. The mode preserves progress through its [plan lifecycle](../references/plan-lifecycle.md); focused work needs only a concise record. When no design exists, steps 1 and 2 establish it before implementation.

1. Reuse the supplied subsystem findings when they trace the affected behavior and still match the current code. Run [how](../../how/SKILL.md) for missing or stale parts. Keep the findings and source references available for the design and implementation briefs.
2. Identify the design decisions that remain open. Reuse an approved spec or design when it settles them and its constraints still hold. Otherwise run [architect](../../architect/SKILL.md#invocation-contract) in `design-only` mode for the unresolved decisions, passing the accepted findings, constraints, and existing decisions. Architect returns a design package; this playbook owns implementation. Record the chosen design or the approved source being reused.
3. Write the throughput checkpoint as four todo items. A dimension that genuinely does not apply (single file, no fan-out) keeps its item with `n/a: <reason>` rather than being dropped:
   - **Blocking first steps.** Gates run before fan-out.
   - **Independent workstreams.** Disjoint files, services, or layers parallelize. Shared writes serialize.
   - **Shared mutable state.** Default to splitting the target per [Separate before serializing shared state](../../principles/references/separate-before-serializing-shared-state.md). Serialize only for real invariants.
   - **Smallest safe decomposition.** If one worker is best, name why.
4. Dispatch the implementation through [delegate](../../delegate/SKILL.md) using the Feature implementer role in [Delegate roles](../references/delegates.md). Pass the accepted findings and design, file scope, success criteria, verification commands, and a named data shape per [Type system discipline](../../principles/references/type-system-discipline.md). The parent inspects the delegate's diff and verification evidence before acceptance. If implementation reveals a design question the accepted package cannot answer, return that question and evidence to step 2. This parent acceptance check remains mandatory; [Laziness protocol](../../principles/references/laziness-protocol.md) does not override it. The delegate owns its diff directly and returns questions or requests for further work to the parent. Preserve shared primitives across every consumer and verify each one.
5. Verify on the matching surface. "Inconclusive" or wrong-surface is not a pass; flag it.
6. Rebase into small, ordered commits; stack follow-ups. Apply [Prove it works](../../principles/references/prove-it-works.md) to each small unit before the next.
7. If the design is contested, run [Interrogate](../../interrogate/SKILL.md#route) with `mode=adversarial` before shipping. Resolve its findings against the evidence and user's requirements.
8. Run [Opening a PR](opening-a-pr.md).

Code-coupled work goes to a single leaf owner with the checkpoint in its brief. The parent dispatches independent slices after the blocking phase, such as audits, cross-subsystem investigations, or competing experiments. Rewrite the checkpoint at phase boundaries; the parent spawns a fresh owner rather than chaining interrupts.

**Reply:** what you built, what you chose and why, open decisions. Tables for design alternatives.
