---
name: swarm
description: "Fan out N parallel workers over slices or races, drain them, and return one report. Use for /swarm, 'swarm this', parallel coverage, races, gauntlets, and exploration sweeps."
---

# Swarm

Fan out N parallel workers. They cover separate slices, race the same brief, or mix both. You wait, aggregate, and return one report.

Model selection comes from `docs/agents/models.md`, written by `/setup-ayvbrg-stack`. This skill uses `swarm workers`. A missing route inherits the parent model.

The **dispatching-parallel-agents** skill decides *whether* to fan out and owns the brief shape. This skill is what you run once that gate passes and N is more than two.

## Start

Open a todolist with one entry per phase before launching anything.

1. Frame
2. Fan out
3. Aggregate
4. Report

## Phase A: Frame

1. State the done predicate and the artifact or report the swarm returns.
2. Choose the shape. Partition into slices, race N workers on identical briefs, or mix both. For a race or a mixed shape, declare the selection rule before spawning. First pass, rank all, or best of N.
3. Set N from the user or derive it from the shape. N is total workers, not how many run at once.
4. Choose the workers. In-harness subagents for reading and reporting use the `swarm workers` route and spawn as `ayvbrg-agent` so the mode and its principles survive the context boundary. An external coding agent goes through the **Delegate** playbook when the work needs a different model or its own long-running context. For a model race, name each arm and its route entry before spawning.
5. Give each worker that writes its own writable output. A worktree, a branch, or `/tmp/swarm-<slug>/worker-<n>/`. N workers sharing one path fails **principle-separate-before-serializing-shared-state**.
6. Before spawning, check whether a script would do it in one pass. A deterministic lever beats fan-out, per **principle-build-the-lever**. Fan out for judgment and coverage, not for work a loop can do.

## Phase B: Fan out

Spawn all N in one batch rather than one at a time.

Every brief stands alone. A worker sees none of this conversation, so include the goal, the exact slice or race arm, the constraints, how to verify, and what to report. Reports come back as `PASS`, `ISSUES`, or `BLOCKED` with evidence.

A read-only worker gets that boundary stated. It does not edit, commit, or delegate further.

When a worker drops out, proceed with N-1 and record it. A silent dropout reads as coverage you do not have.

## Phase C: Aggregate

Read the terminal results. For coverage, every required slice needs a result. For a race, apply the selection rule you declared in Phase A rather than the one that now looks convenient.

What comes back is a claim. Spot-check any finding you are about to act on against the real artifact.

Keep a compact result table, one-line evidenced issues, and explicit gaps or dropouts. Raw worker dumps stay out of the report.

## Phase D: Report

One consolidated report. The table, the issue one-liners, the gaps and dropouts, and the selection rule when you used one.

**Reply:** the result table, the confirmed issues with evidence, what went uncovered, and which workers dropped out.
