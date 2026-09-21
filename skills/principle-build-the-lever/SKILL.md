---
name: principle-build-the-lever
description: "Use when nontrivial edits, analysis, or checks need a reproducible tool or shared delegate recipe."
---

# Build the lever

For nontrivial work, use a tool that performs or proves the change. Reuse an adequate existing tool. Otherwise build the smallest codemod, script, generator, query, or shared delegate recipe that makes the work reproducible.

- Establish the recipe on one unit. Run the tool on that unit and compare the result with the expected change before using it for the rest.
- Make the tool safe to rerun. Apply [Make operations idempotent](../principle-make-operations-idempotent/SKILL.md).
- Prefer one deterministic pass over delegates applying the same mechanical edit by hand.
- When delegation is needed, give workers one immutable recipe containing the verification contract and file boundaries. Keep it outside their write scope.
- Keep the executable artifact or shared recipe available to reviewers. A citation to this principle needs an actual file or existing command behind it.
- Commit the tool when the work or its proof must outlive the session.

Trivial edits need no new tool. [Laziness protocol](../principle-laziness-protocol/SKILL.md) keeps the tool smaller than the problem. [Encode lessons in structure](../principle-encode-lessons-in-structure/SKILL.md) handles recurring rules; this principle makes the current task repeatable.
