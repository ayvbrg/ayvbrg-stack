---
name: arena
description: "Run parallel candidates, select a base, and graft the strongest parts."
disable-model-invocation: true
---

# Arena

Fan out attempts at the same task, select one base, graft useful parts from the others, and verify the result.

## Frame

1. State the artifact each candidate must produce.
2. For module or interface work, load `codebase-design` grounding and pass it to every candidate and judge.
3. Write three to six criteria that distinguish a good result for this task.
4. Use caller-supplied delegate specifications when present. Otherwise use the Diversity panel in `../ayvbrg-mode/references/delegates.md`.
5. Give each candidate an isolated output path.
6. Set the minimum completed candidate count. Default to two.

The task, grounding, and rubric are fixed before dispatch. Candidates see the task and grounding. Judges also see the rubric.

## Fan out

Start every candidate together. Each writes the artifact and a short rationale naming alternatives considered and rejected.

Apply the delegate registry's CLI degradation rule. A candidate that fails after starting is a dropout, not a replacement slot. Stop before selection when fewer than the recorded minimum finish.

## Select

After candidates finish, start one available Diversity panel row as a read-only judge. At the same time, read every candidate end to end and score it criterion by criterion.

The judge scores the same rubric and recommends a base. When the two picks agree, record the shared reason. When they disagree, compare the rationales and identify either a missed fact or an ambiguous criterion before choosing.

Prefer the design a maintainer can extend without breaking invariants. When candidates tie, choose the smaller interface and lower reader load.

## Graft

Inspect every losing candidate for ideas worth moving into the base. Port only changes that preserve one coherent design. Record each graft and rejection.

Convergence needs no graft. Wide divergence means the frame was weak. Tighten it and rerun rather than averaging incompatible designs.

## Verify

Run the synthesized artifact through the task's real acceptance path. The arena does not earn a pass.

Return one artifact and one short note naming the base, scores, grafts, rejections, dropouts, and verification result.
