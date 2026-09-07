---
name: architect
description: "Use when designing or changing module boundaries, public interfaces, ownership, or core types, choosing between competing designs, or when a workflow requests a design-only sketch before implementation."
disable-model-invocation: true
---

# Architect

Design before implementing. Sketch types, function signatures, class shapes, and module boundaries with `not implemented` bodies and pseudocode. Synthesize across multiple model perspectives, then fill in code against the chosen sketch. If implementation proves the sketch wrong, throw it out and redesign.

## Invocation contract

Default to design and implementation when invoked on its own. When the caller requests `design-only` or assigns implementation elsewhere, return the design package after synthesis. Limit writes to the requested sketch and rationale artifacts; leave application implementation to the caller. This is a completed handoff, not a request for another approval.

Accept existing subsystem findings, source references, constraints, and approved decisions as inputs. Reuse what still applies and investigate only missing or changed context. Keep settled decisions as constraints unless new evidence invalidates them. Pass these inputs and the invocation mode to candidate runners.

## Phases

Track Ground and Sketch for `design-only`. For the default invocation, also track Agree, Implement, and Scrap. Honor an explicitly requested checkpoint.

## Phase A: Ground the problem

Run [codebase-design](../codebase-design/SKILL.md). Use its module, interface, seam, adapter, depth, leverage, and locality vocabulary throughout the design. When the task reshapes existing modules, read [Deepening](../codebase-design/DEEPENING.md). Pass the resulting seam and dependency constraints to every Phase B candidate.

Use the supplied findings to trace each affected subsystem. Run [how](../how/SKILL.md) only for missing or stale parts; a completed trace from the caller does not need another explanation pass. When existing structure is the constraint or the design must push back on it, assess the structure using the [critique rubric](../how/references/critique-rubric.md). The owning agent performs this assessment.

Grounding must trace the relevant behavior, not just name files. If the design redefines ownership or layering and the supplied context does not explain the existing rationale, run [why](../why/SKILL.md) so that rationale becomes a constraint.

Reuse a current trace of the closest shipped analogue, or trace it before sketching. Map where it registers, validates, persists, routes, bills, and reaches consumers. That map is the default contract. Use a different contract only when code, history, or an affected consumer shows why the precedent cannot carry the new case.

For genuinely greenfield work, skip only the existing-system tracing. Keep the [codebase-design](../codebase-design/SKILL.md) grounding.

## Phase B: Sketch

Run [arena](../arena/SKILL.md) using the design-sketch task, Phase A grounding, and [runner prompt](references/runner-prompt.md). Use Arena's default Diversity panel from [Delegate roles](../ayvbrg-mode/references/delegates.md#diversity-panel).

Pass the [runner prompt](references/runner-prompt.md) as each runner's prompt. Each candidate produces a design package shaped per the [rationale template](references/rationale-template.md): the caller's usage written first, then the type sketch, function signatures, module map, and prose rationale derived from it.

Design it twice. Require at least two structurally distinct candidates before synthesis, even when the first looks sufficient. This applies [Exhaust the design space](../principle-exhaust-the-design-space/SKILL.md). Explore distinct shapes for the unresolved design while honoring the caller's settled constraints.

Screen every candidate against [`references/design-red-flags.md`](references/design-red-flags.md) before synthesis. Reject or revise shallow modules, information leakage, temporal decomposition, and pass-through methods.

Compare viable candidates on interface depth. Prefer the design that hides more complexity behind a smaller, simpler public surface. A rich interface can keep call chains short by concentrating capability instead of scattering it across layers.

Arena returns one synthesized design package. The synthesis decision populates the rationale's "Synthesis decision" section.

For `design-only`, return the package with reused decisions, new decisions, remaining uncertainties, and implementation guidance, then stop. The caller continues its workflow. Phases C through E apply to the default invocation.

## Phase C: Agree (opt-in)

Default: proceed directly to implementation with the synthesized design. No human checkpoint.

Opt in to a checkpoint when the invoker adds "stop for a checkpoint" while invoking `architect`, says "stop and show me before implementing," or similar. Then surface the synthesized design and pause for sign-off.

The synthesis may ship as its own scaffold commit. The owning agent checks the synthesized sketch against the requirements before implementation. Use [Interrogate](../interrogate/SKILL.md#activation-boundary) only when its activation boundary applies.

If the human pushes back on the shape (in a checkpoint or after the fact), treat that as Phase A evidence. Re-ground and re-run Phase B before writing more code.

## Phase D: Implement against the sketch

Replace `not implemented` bodies with code, pseudocode with logic. The synthesized sketch is the contract.

Deviations from the sketch are signal worth surfacing, not friction to absorb silently. If a function needs a parameter the sketch didn't anticipate, ask whether the sketch was wrong, the requirement was missed, or the implementation is overreaching. Surface it; don't bolt it on.

## Phase E: Scrap when the architecture is wrong

If implementation keeps producing friction the sketch cannot absorb, throw it out and apply [Redesign from first principles](../principle-redesign-from-first-principles/SKILL.md) with [Fix root causes](../principle-fix-root-causes/SKILL.md).

The signal is a _pattern_, not single instances. Tells:

- The same shape of workaround appearing repeatedly across unrelated code.
- Multiple unrelated edge cases that all need special-case branches.
- Types that need escape hatches (`any`, casts, optional fields always set in practice) to compile.
- The "we need a lock" reflex when the sketch said the state wasn't shared.
- Callers having to know the abstraction's internal rules to use it.
- Two or more independent Phase D deviations of the same shape across the implementation. Surfacing deviations is Phase D's job; a repeated pattern of them is Phase E's trigger.

Repeated friction across independent paths triggers a redesign. A lone hard case does not.

When you scrap:

1. Reuse the implementation findings and run [how](../how/SKILL.md) for any missing trace. The implementation lessons become inputs to the new design.
2. Apply [Redesign from first principles](../principle-redesign-from-first-principles/SKILL.md) with the new constraints.
3. Apply [Minimize reader load](../principle-minimize-reader-load/SKILL.md); the new sketch starts smaller.
4. Return to Phase B and re-run [arena](../arena/SKILL.md).

## Outputs

The caller's usage is written first and the type sketch derived from it. One file with new types and signatures for small changes; module map plus type definitions for larger work. The rationale ships alongside, shaped per the [rationale template](references/rationale-template.md), including the usage sketch and the synthesis decision.
