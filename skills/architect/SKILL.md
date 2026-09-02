---
name: architect
description: "Sketch types, signatures, and module structure before implementation."
disable-model-invocation: true
---

# Architect

Design before implementing. Sketch types, function signatures, class shapes, and module boundaries with `not implemented` bodies and pseudocode. Synthesize across multiple model perspectives, then fill in code against the chosen sketch. If implementation proves the sketch wrong, throw it out and redesign.

## Phases

Track Ground, Sketch, Agree, Implement, and Scrap in the task list.

## Phase A: Ground the problem

Run the **codebase-design** skill. Use its module, interface, seam,
adapter, depth, leverage, and locality vocabulary throughout the design. When
the task reshapes existing modules, read its `DEEPENING.md` reference. Pass the
resulting seam and dependency constraints to every Phase B candidate.

Build a real mental model of every system the new code touches. Run the **how** skill over the relevant subsystems. When existing structure is the constraint or the design must push back on it, run the **interrogate** skill and add `../how/references/critique-rubric.md` as a review lens.

Naming a file isn't grounding. Produce the traced model `how` prescribes. If the design redefines ownership or layering, run the **why** skill on the existing shape so the rationale becomes a constraint, not a guess.

Trace the closest shipped analogue before sketching. Map where it registers,
validates, persists, routes, bills, and reaches consumers. That map is the
default contract. Use a different contract only when code, history, or an
affected consumer shows why the precedent cannot carry the new case.

For genuinely greenfield work, skip only the existing-system tracing. Keep the
`codebase-design` grounding.

## Phase B: Sketch

Run the **arena** skill using the design-sketch task, Phase A
grounding, and `references/runner-prompt.md`. Use Arena's default Diversity
panel from `../ayvbrg-mode/references/delegates.md`.

Pass `references/runner-prompt.md` as each runner's prompt. Each candidate
produces a design package shaped per `references/rationale-template.md`: the
caller's usage written first, then the type sketch, function signatures, module
map, and prose rationale derived from it.

Design it twice. Require at least two structurally distinct candidates before synthesis, even when the first looks sufficient. This is the **exhaust-the-design-space** principle skill made concrete. Whole-shape alternatives, not point fixes inside one shape.

Screen every candidate against [`references/design-red-flags.md`](references/design-red-flags.md) before synthesis. Reject or revise shallow modules, information leakage, temporal decomposition, and pass-through methods.

Compare viable candidates on interface depth. Prefer the design that hides more complexity behind a smaller, simpler public surface. A rich interface can keep call chains short by concentrating capability instead of scattering it across layers.

Arena returns one synthesized design package. The synthesis decision populates the rationale's "Synthesis decision" section.

## Phase C: Agree (opt-in)

Default: proceed directly to implementation with the synthesized design. No human checkpoint.

Opt in to a checkpoint when the invoker adds "stop for a checkpoint" while invoking `architect`, says "stop and show me before implementing," or similar. Then surface the synthesized design and pause for sign-off.

The synthesis may ship as its own scaffold commit. For adversarial pressure before implementation, run the **interrogate** skill on the synthesized sketch.

If the human pushes back on the shape (in a checkpoint or after the fact), treat that as Phase A evidence. Re-ground and re-run Phase B before writing more code.

## Phase D: Implement against the sketch

Replace `not implemented` bodies with code, pseudocode with logic. The synthesized sketch is the contract.

Deviations from the sketch are signal worth surfacing, not friction to absorb silently. If a function needs a parameter the sketch didn't anticipate, ask whether the sketch was wrong, the requirement was missed, or the implementation is overreaching. Surface it; don't bolt it on.

## Phase E: Scrap when the architecture is wrong

If implementation keeps producing friction the sketch cannot absorb, throw it out and apply **principle-redesign-from-first-principles** with **principle-fix-root-causes**.

The signal is a _pattern_, not single instances. Tells:

- The same shape of workaround appearing repeatedly across unrelated code.
- Multiple unrelated edge cases that all need special-case branches.
- Types that need escape hatches (`any`, casts, optional fields always set in practice) to compile.
- The "we need a lock" reflex when the sketch said the state wasn't shared.
- Callers having to know the abstraction's internal rules to use it.
- Two or more independent Phase D deviations of the same shape across the implementation. Surfacing deviations is Phase D's job; a repeated pattern of them is Phase E's trigger.

Repeated friction across independent paths triggers a redesign. A lone hard case does not.

When you scrap:

1. Run the **how** skill over what's been built. The implementation lessons enter the new design as inputs, not vibes.
2. Apply `principle-redesign-from-first-principles` with the new constraints.
3. Apply `principle-minimize-reader-load`; the new sketch starts smaller.
4. Return to Phase B and re-run arena.

## Outputs

The caller's usage is written first and the type sketch derived from it. One file with new types and signatures for small changes; module map plus type definitions for larger work. The rationale ships alongside, shaped per `references/rationale-template.md`, including the usage sketch and the synthesis decision.
