---
disable-model-invocation: true
name: principle-build-the-lever
description: "Use for repetitive edits, reproducible analysis, or verification that needs a reusable tool."
---
# Build the Lever

Use a tool when it makes the work repeatable or its result easier to verify.

**Why:** Two payoffs. Throughput: a codemod, generator, or script does the work the same way every time and reruns for free. Confidence: the tool is one artifact a reviewer can read and rerun to check the work. Hand-done changes can only be re-verified by redoing them. A deterministic script turns "trust me" into "run this".

**Pattern:** Reuse an existing tool first. Build one when repeated manual work or a hard-to-check result justifies its maintenance cost.

- When building a tool, do the first unit by hand to learn the recipe. Prove the tool by rerunning it on that unit and comparing results. Make it safe to rerun.
- Codemod or script for edits, generator for repetitive files, a dump-to-sqlite query for analysis, a rerunnable check for verification.
- A deterministic lever beats fan-out. If the tool can process every unit in one pass, run it yourself. Don't fan out delegates to hand-apply what a script can do.
- When you fan work out to subagents, write the lever as a skill they all read: the recipe, the verification contract, and the do-not-touch fences in one artifact. Keep it outside the delegates' write scope so they can't quietly edit the contract.
- Record the tool and command used, including when the tool already exists. Add a file only when the task needs a new reusable tool.
- Commit the lever when the work outlives the session.

**Balance:** A one-off can earn a tool when the tool makes the result checkable. Follow the [Laziness Protocol](../principle-laziness-protocol/SKILL.md) for size and [Prove It Works](../principle-prove-it-works/SKILL.md) for sufficient evidence.

Distinct from [Encode Lessons in Structure](../principle-encode-lessons-in-structure/SKILL.md), which makes a recurring instruction a durable guardrail. This is throughput and reviewability on the work in front of you. For scripting the verification itself, see [Prove It Works](../principle-prove-it-works/SKILL.md).
