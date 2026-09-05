---
name: principle-exhaust-the-design-space
description: "Use when a novel interaction or architecture lacks a local precedent, several approaches remain viable, or a workflow needs competing sketches before committing to a design."
disable-model-invocation: true
---

# Exhaust the design space

When a novel interaction or architectural decision has no established precedent, explore several concrete alternatives before implementation. Building the wrong thing costs more than exploring three options.

**The rule.** When the right answer is not obvious, build 2-3 competing prototypes or sketches. Compare them side by side. Commit to a design only after the comparison. The alternatives must differ in approach, not just appearance.

**When it applies:**

- Novel UI interactions (no prior art in the codebase)
- Architectural choices with multiple viable approaches
- Product design decisions where user experience depends on feel, not logic

**When it doesn't:**

- Mechanical implementation where the pattern is established
- Bug fixes or refactors with a clear target state
- Changes where constraints dictate a single viable approach
