---
name: principle-encode-lessons-in-structure
description: "Use when an instruction or correction recurs, a test failure exposes a repeated pattern, or a workflow needs to choose between another prose rule and enforcement through types, lint, helpers, or runtime checks."
disable-model-invocation: true
---

# Encode lessons in structure

Encode recurring fixes in tools, code, metadata, or automation instead of textual instructions. Every error, human correction, and unexpected outcome is a learning signal. Capture it, route it, and close the loop.

**Why:** Textual instructions are easy to miss. They require the reader to notice, remember, and comply. Lint rules, metadata flags, runtime checks, and automation scripts enforce the rule without cooperation.

**Pattern:** When you catch yourself writing the same instruction a second time:
1. Ask: can this be a lint rule, a metadata flag, a runtime check, or a script?
2. If yes, encode it. Delete the instruction.
3. If the rule requires judgment, make the instruction more prominent and add an example of the failure mode.

**Choose the strongest enforcement.** When several mechanisms would work, choose the strongest the situation allows, in this order:

1. A type that makes the invalid state impossible to compile.
2. A lint rule or API ban that fails CI.
3. A canonical helper.
4. A runtime check.

Agents copy the surrounding code, so a weaker guard becomes the next template.

**Corollary:** If the fix is structural, use only the structural fix. Repeated instructions are a symptom of the missing mechanism.

**Feedback loop:**

- **Capture every correction.** When the human intervenes or tests fail, decide if it's a one-off or a pattern.
- **Route to the right layer.** One-off -> brain note. Recurring fix -> skill or lint rule. Systemic issue -> principle.
- **Close the loop.** Don't just record. Apply now or create a concrete todo.

**Anti-patterns:**

- Acknowledging without recording ("I'll keep that in mind" does not persist)
- Recording without routing (a brain note about a lint rule that should exist is wasted unless the lint rule gets implemented)
- Fixing without generalizing (fixing one instance while leaving the recurring pattern intact)
