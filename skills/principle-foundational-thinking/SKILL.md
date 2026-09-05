---
name: principle-foundational-thinking
description: "Use when choosing core data structures before logic, sequencing shared types or verification infrastructure before dependent features, or deciding whether an increment establishes a coherent abstraction."
disable-model-invocation: true
---

# Foundational thinking

Structural decisions preserve future options. Code-level decisions protect simplicity. Over-engineering often commits to a design too early. The right foundational data structure keeps options open.

**Data structures first.** Get the data shape right before writing logic. The right shape makes downstream code obvious. Define core types early, trace every access pattern, and choose structures that match the dominant paths. A late data-structure change requires a rewrite. Early, it is often a one-line diff.

At code level, DRY the structure, not every line. Types and data models should converge. Three similar statements still beat a premature abstraction. Prefer explicit over clever. Test behavior and edge cases, not line counts.

For concurrent ownership, apply [Separate before serializing shared state](../principle-separate-before-serializing-shared-state/SKILL.md).

**Scaffold first.** If something helps every later phase, do it first. Ask "does every subsequent phase benefit from this existing?" CI, linting, test infrastructure, and shared types are scaffold. Preserve future options through sequence. Set up infrastructure before features, and add tests before fixes. Keep commits small and single-purpose.

Each increment should land a coherent abstraction or deepen one that exists. Do not spread a new capability across callers as special-case coordination.

Subtraction comes before scaffolding: remove dead weight first, then lay foundations.
