---
name: swarm
description: "Fan out N parallel workers, drain them, and return one report. Use when the user says 'Call the Skill tool with `swarm`', 'swarm this', or asks for parallel coverage, races, gauntlets, or exploration."
disable-model-invocation: true
---

# Swarm

Fan out N parallel workers. They may cover separate slices, race the same brief, or mix both. The parent waits, aggregates, and returns one report.

## Start

Open a todolist with one entry per phase before launching anything.

1. Frame
2. Fan out
3. Aggregate
4. Report

## Phase A: Frame

1. State the done predicate and the artifact or report the swarm must return.
2. Choose the shape. Partition into slices, race N workers on identical briefs, or mix both. For a race or mixed shape, declare `first pass`, `rank all`, or `best-of` before spawning.
3. Set N from the user or derive it from the shape. N is the total worker count, not the harness concurrency limit. For a model race, the worker role's route count sets N.
4. Pick the worker role. Use the caller's role, or `swarm workers` when none was supplied. Resolve it through `~/.agents/rules/models.md`; the route names the skill to invoke and the model parameters to pass. Reuse a single resolved route across slices. For a model race, use each entry in the resolved route list as one arm.
5. Give each worker its own writable output when it writes. Use a worktree, branch, or `/tmp/swarm-<slug>/worker-<n>/`.

## Phase B: Fan out

Dispatch all N workers in one batch using the resolved worker role. Give each worker its exact slice or race arm and its output path.

When a worker must start from a non-default branch, give it a prepared worktree and name that path in its brief.

Every brief stands alone. Include the goal, scope, exact slice or race arm, how to verify, and what to report. Reports use `PASS`, `ISSUES`, or `BLOCKED` with evidence.

If a worker drops out, proceed with N-1 and note it.

## Phase C: Aggregate

Read the terminal results. For coverage, every required slice needs a result. For a race, apply the selection rule declared up front. Use first pass, rank all, or best-of. Do not paste raw worker dumps.

Keep a compact result table, one-line evidenced issues, and explicit gaps or dropouts.

## Phase D: Report

Return one consolidated in-chat report with the table, issue one-liners, gaps or dropouts, and the race rule when used.
