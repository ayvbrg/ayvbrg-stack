# Foundational thinking

Structural decisions preserve future options. Code-level decisions protect simplicity. Over-engineering often commits to a design too early. The right foundational data structure keeps options open.

Choose the data model through [Type system discipline](type-system-discipline.md) before sequencing its dependent work.

For concurrent ownership, apply [Separate before serializing shared state](separate-before-serializing-shared-state.md).

**Scaffold first.** If something helps every later phase, do it first. Ask "does every subsequent phase benefit from this existing?" CI, linting, test infrastructure, and shared types are scaffold. Preserve future options through sequence. Set up infrastructure before features, and add tests before fixes. Test behavior and edge cases, not line counts. For direct verification and small, single-purpose commits, apply [Prove it works](prove-it-works.md).

Each increment should land a coherent abstraction or deepen one that exists. Do not spread a new capability across callers as special-case coordination.

Before scaffolding, apply [Minimize reader load](minimize-reader-load.md) to remove dead weight.
