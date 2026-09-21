---
name: principle-outcome-oriented-execution
description: "Use when a planned rewrite needs explicit verification boundaries for temporary breakage."
---

# Outcome-oriented execution

For a planned rewrite or migration, converge on the intended architecture without adding throwaway compatibility code merely to keep every intermediate edit stable.

- Declare the phase boundaries and where temporary breakage is acceptable before starting.
- Keep temporary breakage scoped, reversible, and inside a unit that has not yet reached its verification boundary.
- Run focused checks for actively changed areas during the migration.
- Restore the required checks before completing the unit or handing it to dependent work.
- Run full relevant static and runtime verification before declaring the plan complete.

[Sequence verifiable units](../principle-sequence-verifiable-units/SKILL.md) still requires each completed unit to pass before the next begins. This principle changes the edits allowed inside a unit, not the verification or delivery gates.
