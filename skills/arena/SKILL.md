---
name: arena
description: "Spawn N parallel candidates at the same task, pick a base, graft the strongest parts of the losers into it. Use for /arena, 'arena this', or when one attempt at a nontrivial artifact would lock in the wrong shape."
---

# Arena

Fan out N parallel attempts at the same task. Read every candidate end to end. Pick the strongest as the base. Graft the best ideas from the others into it. Verify the result.

Model selection comes from `docs/agents/models.md`, written by `/setup-ayvbrg-stack`. This skill uses `arena runners` and `arena cross-judge pool` unless its caller supplies a more specific panel route. A missing route inherits the parent model.

The **architect** skill runs this for design exploration. Reach for it directly when one attempt at a nontrivial artifact would lock in the wrong shape.

## Start

Open a todolist with one entry per phase before launching anything. The arena runs autonomously, and the list is what keeps a phase from silently disappearing.

1. Frame
2. Fan out
3. Cross-judge
4. Pick
5. Graft
6. Verify

## Phase A: Frame

Every candidate gets the same prompt, so the prompt is the contract. Get it right before spawning anything.

1. State the artifact each candidate produces.
2. Derive the rubric. Say what success looks like for this task, then turn it into three to six gradeable criteria. Concrete reads "adds a dry-run flag that skips writes". Vague reads "the code is correct". The rubric is the picker's tool in Phase D, and the candidates never see it.
3. Pick the runners from `arena runners`, or from the caller's panel route when it supplied one. Launch one candidate per configured entry. Diversity of model family beats count, because two runs of one model agree with each other for reasons that have nothing to do with the task. Route entries outside the current harness through the **Delegate** playbook.
4. Assign output paths. Each candidate writes to its own worktree, or to `/tmp/arena-<slug>/candidate-<n>/`. N candidates writing to one path is shared mutable state and fails **principle-separate-before-serializing-shared-state**.

## Phase B: Fan out

Spawn all N in one batch, each with the task, the path to the shared grounding, its own output path, and instructions to produce both the artifact and a short rationale.

The rationale is mandatory. Without it you cannot tell whether a candidate's structure is principled or accidental, which makes Phase E grafting guesswork. Each rationale names the alternatives it considered and what it rejected.

When a candidate produces no output, proceed with N-1 and record the dropout.

## Phase C: Cross-judge

After every candidate has finished, choose one entry from `arena cross-judge pool` whose model family differs from your own when possible, then spawn that read-only judge. It sees the rubric and the candidates by path label, scores each criterion, and recommends a base with its reasoning.

Wait for the candidates to finish first. A judge spawned while they are still writing reads partial output and reports it as failure.

## Phase D: Pick a base

Read every candidate end to end before picking. Skimming N candidates surfaces whichever one looks most familiar, which is not the same as best.

Score criterion by criterion rather than on holistic feel, then compare against the cross-judge. Agreement confirms the pick. Disagreement means one of you is biased or the rubric was ambiguous, so read both rationales before deciding.

Pick the base a future maintainer can extend most easily without breaking invariants. When two feel tied, take the cleaner boundary or the smaller surface, per **principle-laziness-protocol**.

Record the pick, the reason, and the judge's verdict in a synthesis note beside the base artifact.

## Phase E: Graft

Walk each losing candidate once more for what is worth porting. The signal is usually one or two things per candidate rather than most of it.

Fold each graft in by hand, per **principle-redesign-from-first-principles**. Pasting mechanically produces an artifact that no single mental model explains.

Record what you grafted, from which candidate, and what you rejected and why. The rejections are the highest-signal part of the record, because the next reader learns from what you considered and dropped.

Convergence on one shape is a strong agreement signal. Note it and ship the consensus rather than manufacturing a graft. Wild divergence means Phase A was under-specified, so reframe and re-run rather than averaging it.

## Phase F: Verify

The synthesized artifact meets the same bar as anything else, per **principle-prove-it-works**. Running an arena earns no pass.

When verification surfaces something the arena missed, either Phase A was wrong and you re-frame, or a candidate caught it and you missed the graft and you return to Phase E.

**Reply:** the synthesized artifact, the base and why, the grafts with their source candidate, the rejections, any dropouts, and the verification result.
