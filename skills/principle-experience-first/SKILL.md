---
name: principle-experience-first
description: "Use when product or technical tradeoffs affect end users, API consumers, or maintainers, or when choosing features, controls, and interaction details around the user's core workflow."
disable-model-invocation: true
---

# Experience first

The product is the experience. Every technical decision either helps or hurts it. When implementation convenience conflicts with user delight, choose delight.

- Require every feature, control, and option to earn its place.
- Prefer a polished experience with three features to a rough one with ten.
- Prototype before you commit to a design. Design decisions are cheaper in throwaway HTML than production code.
- Refine transitions, alignment, spacing, feedback, and error states.
- Tighten the core loop. Every feature should serve the central workflow or stay out of its way.

The user is whoever consumes the work. For a UI that is the end user. For a library or an internal API it is the colleague who imports it. The engineer who maintains the code next is a user too. Weigh their experience the same way, and explain the impact from their perspective.

Foundations should serve the experience, not the other way around. [Foundational thinking](../principle-foundational-thinking/SKILL.md) governs the sequence of work. This principle governs the target.
