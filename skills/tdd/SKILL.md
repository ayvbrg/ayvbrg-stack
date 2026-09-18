---
name: tdd
description: "Use when the user or a workflow wants test-first feature development or bug repair, asks for \"red-green-refactor\", or needs integration tests that verify behavior through agreed public interfaces."
disable-model-invocation: true
---

# Test-driven development

Use the red → green loop to test behavior through public interfaces. Every section applies on every cycle. Consult them before and during the loop.

When you explore the codebase, read its `CONTEXT.md` if one exists. Use the project's domain language for test names and interfaces, and follow the ADRs for the affected area.

## What a good test is

Verify behavior through public interfaces. Tests should survive changes to internal structure when behavior stays the same. A test such as "user can check out with a valid cart" states the capability it verifies.

See [test examples](tests.md) and [mocking guidelines](mocking.md).

## Seams: where tests go

A **seam** is the public boundary where a test observes behavior. Test at that interface without accessing internals.

**Test at the best supported seam.** Before writing tests, record the seams under test. Reuse a boundary from the spec, design decisions, conversation, or existing public interface when it covers the current work. When a seam is new or must change, choose the highest appropriate public boundary from codebase evidence and record why. Ask only when the desired behavior itself is unresolved. Choose seams that cover critical paths and complex logic.

When module depth, seam placement, or the public interface is unresolved, consult [Codebase design](../codebase-design/SKILL.md). It owns the shared vocabulary for modules, interfaces, depth, seams, adapters, leverage, and locality. Use it as a reference, not a separate design session.

## Anti-patterns

- **Implementation coupling.** A test mocks internal collaborators, calls private methods, or checks a side channel such as the database instead of the public interface. It breaks after a refactor even though behavior has not changed.
- **Tautological assertions.** A test derives the expected value the same way as the implementation, such as `expect(add(a, b)).toBe(a + b)`. Other examples include a snapshot derived by repeating the implementation or a constant asserted equal to itself. Derive expected values independently from a known-good literal, a worked example, or the spec.
- **Horizontal slicing.** Writing all tests before all implementation commits to test structure before the earlier cycles can inform it. Work in **vertical slices**: one test → one implementation → repeat. Use each cycle's result to choose the next test.

## Rules of the loop

- **Red before green.** Write the failing test first, then only enough code to pass it. Don't anticipate future tests or add speculative features.
- **One slice at a time.** One seam, one test, one minimal implementation per cycle.
- **Refactoring belongs to review.** Run [Interrogate](../interrogate/SKILL.md#route) with `mode=adversarial` on the completed behavior and tests at the review stage. Keep refactoring outside the red → green implementation cycle.
