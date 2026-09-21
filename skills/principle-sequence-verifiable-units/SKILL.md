---
name: principle-sequence-verifiable-units
description: "Use when multi-step changes or stacked delivery need checks between units."
---

# Sequence verifiable units

Break multi-step work into the smallest units that end in a real check. Each unit starts from a known state, makes one coherent change, and passes its check before dependent work begins.

- Establish the intended trunk and current baseline. Refresh or rebase when needed, preserving unrelated work.
- Check each unit before advancing, including units changed by a deterministic tool.
- Order commits and PRs so reviewers can follow the evidence. Useful orders include reproduction before repair, baseline before intervention, deletion before redesign, and shared infrastructure before dependent features.
- Keep delivery commits independently verifiable under the repository's gates. A failing reproduction can be demonstrated during development without publishing an unlandable commit.

[Prove it works](../principle-prove-it-works/SKILL.md) owns direct proof. [Build the lever](../principle-build-the-lever/SKILL.md) makes repeated checks reproducible. [Outcome-oriented execution](../principle-outcome-oriented-execution/SKILL.md) permits planned temporary breakage inside a unit, never an unchecked completed phase.
