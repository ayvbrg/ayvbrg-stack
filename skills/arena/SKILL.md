---
name: arena
description: "Use when the user or a workflow wants competing attempts at the same design or coding task, followed by comparison, base selection, and integration of the strongest compatible ideas."
disable-model-invocation: true
---

# Arena

Fan out attempts at the same task, select one base, graft useful parts from the others, and verify the result.

## Frame

1. State the artifact each candidate must produce.
2. For module or interface work, load [Codebase design](../codebase-design/SKILL.md) and pass its grounding to every candidate and judge.
3. Write three to six criteria that distinguish a good result for this task.
4. Use caller-supplied delegate specifications when present. Otherwise use [Arena candidates](../ayvbrg-mode/references/delegates.md#arena-candidates).
5. Give each candidate an isolated output path.
6. Set the minimum completed candidate count. Default to two.

The task, grounding, and rubric are fixed before dispatch. Candidates see the task and grounding. Judges also see the rubric.

## Fan out

Start every candidate together. Each writes the artifact and a short rationale naming alternatives considered and rejected.

Follow [Delegate's fallback policy](../delegate/SKILL.md#choose-the-runner) for unavailable candidate runners and disclose substitutions. Record a candidate that fails after starting as a dropout without replacing it. Stop before selection when fewer than the recorded minimum finish.

## Select

After candidates finish, dispatch one row from the [Arena judge pool](../ayvbrg-mode/references/delegates.md#arena-judge-pool) as a read-only judge under the same fallback policy. At the same time, read every candidate in full and score it against each criterion.

The judge scores the same rubric and recommends a base. When the two picks agree, record the shared reason. When they disagree, compare the rationales and identify either a missed fact or an ambiguous criterion before choosing.

Prefer the design a maintainer can extend without breaking invariants. When candidates tie, choose the smaller interface and lower reader load.

## Graft

Inspect every losing candidate for ideas worth moving into the base. Port only changes that preserve one coherent design. Record each graft and rejection.

When candidates converge, no graft is needed. When their designs diverge widely, tighten the frame and rerun. Do not average incompatible designs.

## Verify

Run the combined artifact through the task's real acceptance path. Report a pass only when that verification succeeds.

Return one artifact and one short note naming the base, scores, grafts, rejections, substitutions, dropouts, and verification result.
