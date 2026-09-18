---
name: principles
description: "Use when the user invokes principles or an engineering workflow calls for principles on design, implementation, verification, or autonomous execution."
disable-model-invocation: true
---

# Principles

Read this index in full when a workflow calls for Principles. Read each matching reference before applying it. The reference files are parts of this skill, not separate skill invocations. Callers may link directly to a reference when its trigger is already known.

**Core**

- [Foundational Thinking](references/foundational-thinking.md). Shared foundations determine the order of dependent work.
- [Laziness Protocol](references/laziness-protocol.md). A change may carry avoidable code or coordination.
- [Subtract before you add](references/subtract-before-you-add.md). An addition or rewrite can start from a simpler base.
- [Minimize Reader Load](references/minimize-reader-load.md). Code or a diff carries avoidable complexity.
- [Redesign from First Principles](references/redesign-from-first-principles.md). A new requirement, migration, or internal API replacement changes the target shape.
- [Experience First](references/experience-first.md). Product or UX tradeoffs affect the user.
- [Exhaust the Design Space](references/exhaust-the-design-space.md). A novel interaction or architecture has no precedent.

**Architecture**

- [Type System Discipline](references/type-system-discipline.md). Data shape or types should encode invariants.
- [Model the domain](references/model-the-domain.md). Stateful logic or repeated branching exposes a missing domain structure.
- [Migrate callers then delete legacy APIs](references/migrate-callers-then-delete-legacy-apis.md). An internal API replacement permits a coordinated caller migration.
- [Outcome-oriented execution](references/outcome-oriented-execution.md). A planned rewrite needs explicit verification boundaries for temporary breakage.
- [Boundary Discipline](references/boundary-discipline.md). Validation, errors, or adapters cross a system boundary.
- [Make Operations Idempotent](references/make-operations-idempotent.md). Commands or loops face retries and partial runs.
- [Separate Before Serializing Shared State](references/separate-before-serializing-shared-state.md). Concurrent actors may write the same state.

**Verification**

- [Prove It Works](references/prove-it-works.md). Work is nearing completion or needs staged delivery.
- [Sequence verifiable units](references/sequence-verifiable-units.md). Multi-step changes or stacked delivery need checks between units.
- [Test behavior, not implementation](references/test-behavior-not-implementation.md). A test is being written, changed, or retained.
- [Fix Root Causes](references/fix-root-causes.md). A bug or regression needs diagnosis.
- [Attack the premise](references/attack-the-premise.md). Two fixes sharing one premise fail the same gate.

**Delegation**

- [Guard the Context Window](references/guard-the-context-window.md). Large outputs, long files, repeated reads, or broad exploration threaten context.
- [Build the lever](references/build-the-lever.md). Nontrivial edits, analysis, or checks need a reproducible tool or shared delegate recipe.
- [Never Block on the Human](references/never-block-on-the-human.md). A reversible decision can be made from available facts.

**Meta**

- [Encode Lessons in Structure](references/encode-lessons-in-structure.md). A repeated instruction needs mechanical enforcement.

## Provenance

These references combine the user's existing principles with all 23 principles from [Cursor pstack](https://github.com/cursor/plugins/tree/e31650eea443aaea1e84cc15d88c13f40080b275/pstack/skills), retrieved 2026-09-18. Shared topics retain local refinements. The user's autonomy preference replaces upstream confirmation checkpoints with execution inside the requested scope. [MIT license](LICENSE) covers the upstream material.
