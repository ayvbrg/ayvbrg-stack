---
name: figure-it-out
description: "Use when no existing playbook fits, the work is large or cross-cutting, a migration spans many call sites, or the user will review a substantial effort after stepping away."
disable-model-invocation: true
---

# Figure it out

When no playbook fits, design a workflow before writing code. Its phases apply the scientific method and record decisions for a human to review later. Scale rigor to the task, with a bias toward more scrutiny.

Route focused tasks to an existing playbook when one fits: [Bug fix](../ayvbrg-mode/playbooks/bug-fix.md), [Perf issue](../ayvbrg-mode/playbooks/perf-issue.md), [Feature](../ayvbrg-mode/playbooks/feature.md), [Eval](../ayvbrg-mode/playbooks/eval.md), or [Multi-phase plan](../ayvbrg-mode/playbooks/multi-phase-plan.md). Use Figure it out for large or cross-cutting versions of that work, such as a migration across many call sites or a change with several substantial parts. Also use it for work the user reviews after stepping away, even when a smaller version would fit another playbook.

## Start

Open a todolist whose first item is "Load the shared guidance and [Principles section](../ayvbrg-mode/SKILL.md#principles) from [ayvbrg-mode](../ayvbrg-mode/SKILL.md) once, reusing them when already active. Keep Figure it out as the selected workflow and continue here without rerunning workflow selection." Add the phases below as the remaining todos.

## Phase A: Frame

Before starting the run, establish:

- A falsifiable definition of done.
- The scope, estimated units and effort, and known blockers. Report blockers before committing to the run.
- The rigor level, biased high. Require more checks and evidence for irreversible decisions or changes with broad effects. Scale them down for reversible, low-impact steps.

Present the framing and tradeoffs before a long run, then continue the requested work. Ask only when missing product intent blocks the run or the scope or outcome must materially change. Keep reversible independent work moving while that answer is pending.

## Phase B: Design the workflow

Split the work into units that can land independently. Put verification and shared setup before features.

- Build the verification tool and capture the baseline before the change, so the check compares old and new behavior.
- For irreversible design decisions, run [architect](../architect/SKILL.md). Skip it for mechanical work with a concrete shape. Per [Laziness protocol](../principles/references/laziness-protocol.md), do not run a second [arena](../arena/SKILL.md) over a settled design.
- Parallelize independent work and give each worker isolated writes. Use the Figure-it-out worker role from [Delegate roles](../ayvbrg-mode/references/delegates.md#implementation), or the unit's matching implementation role.
- Record the phases for the human to review.

Add the designed steps to the todolist after the Phase C entry and before Phase D. Execute each step through the Phase C loop. Record the Phase D log as each step completes.

## Phase C: Run the loop

For each unit, state the hypothesis and make the smallest change. Measure the real artifact against the completion condition. Keep the change if it advances the work. Otherwise, revert it. Apply [Prove it works](../principles/references/prove-it-works.md) to each unit before the next.

- Inspect the artifact to verify the result. When a check passes unexpectedly, inspect the observation method first. A blank screenshot can pass a check that does not inspect its content.
- Pair delegated work with the Figure-it-out judge from [Delegate roles](../ayvbrg-mode/references/delegates.md#reflection-and-assessment) and inspect the delegates' artifacts yourself. If a worker satisfies the check without meeting the requirement, reset the attempt and strengthen the contract. If the check is wrong, fix it in a separate change.
- Report VERIFIED, NOT VERIFIED, or INCONCLUSIVE. Treat an inconclusive result as unverified and report failures explicitly.

## Phase D: Keep the audit trail

Run [show-me-your-work](../show-me-your-work/SKILL.md) to maintain one canonical TSV with a row per decision and per unit, linking the evidence. Commit the trail when the reviewer needs it to assess confidence in the work. Prefer evidence produced by committed scripts so the reviewer can reproduce it.

## Phase E: Verify and hand back

Check the whole result against Phase A's completion condition on the real product. Encode recurring corrections in a check, lint rule, or script.

**Reply:** the designed playbook, the rigor level and its reason, the decision-trail path, what meets the completion condition, and what remains open.
