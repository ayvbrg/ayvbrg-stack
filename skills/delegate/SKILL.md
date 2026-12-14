---
name: delegate
description: "Delegate a bounded task to a subagent, named model, or delegate role, then accept its work. Use when the user or an applicable workflow explicitly assigns one."
---

# Delegate

Ordinary coding needs no delegation. The caller names a role from the [model table](../ayvbrg-mode/references/delegates.md), or a model with its parameters.

1. **Resolve the settings** per [Role values](references/role-values.md).
2. **Write the brief** to a file and pass its path. Its first line is `Read ~/.agents/skills/ayvbrg-mode/worker.md before anything else.`; the rest is the caller's call.
   - With a local tracker, pass the absolute tracker and plan paths. Tracked work follows [Progress tracking](../ayvbrg-mode/references/progress-tracking.md).
   - Each file has one writer. Concurrent writers get separate worktrees per `docs/agents/worktrees.md`.
3. **Dispatch** on the first route under [Choose the runner](#choose-the-runner), with the [agent role](#agent-role).
4. **[Accept](#accept)** the result.

An upstream `Task` call is a delegate dispatched here: `readonly` is its write boundary, and `run_in_background` means dispatch now and collect the same child later.

## Agent role

Every delegate runs the `ayvbrg-agent` definition unless the orchestrator selects another, even where an upstream workflow says `generalPurpose`. A table role such as `feature, refactoring` picks the model and effort, not the definition. Each runner reference says how to load it; a runner that cannot gets the definition's full text in the brief.

## Choose the runner

The saved runner picks the provider, not the transport. Take the first route that applies.

1. **T3 Code:** [T3 Code delegation](references/t3-code.md). A rejection gets no unasked fallback.
2. **Herdr** (`HERDR_ENV=1`): a visible pane per [Herdr](references/herdr.md), with no native or headless fallback.
3. **Rex** (`REX_BLOCK` set): a visible pane per [Rex](references/rex.md), with no fallback.
4. **Same harness:** the native tool, `spawn_agent` in Codex or `Agent` in Claude Code, per [Native subagents](references/native.md). `pi` and `antigravity` have no model-selecting native route.
5. **Otherwise:** a [CLI task](references/cli-tasks.md) with the [Pi](references/pi-cli.md), [Codex](references/codex-cli.md), [Claude Code](references/claude-cli.md), or [Antigravity](references/antigravity-cli.md) runner.

When the selection is unavailable, follow [Failure diagnosis](references/failures.md), report the requested and actual settings, and leave the assignment unfilled when no permitted runner remains.

## Writer handoff

Start each independent assignment in a fresh agent. Resume only a follow-up to the same assignment, through its recorded session ID, never a shell task ID. After an interruption or a failed resume, start fresh with consolidated scope.

Before anyone else writes a delegate's files, collect its turn and establish that it stopped; a report or result file alone releases nothing. Stopped means: a native agent closed through its lifecycle tool, a CLI process exited, a Herdr or Rex pane closed, or a T3 task meeting [T3 lifecycle](references/t3-code.md#collect-and-release). Then inspect its diff before one successor takes over.

## Accept

Read the final reply, inspect the diff, and run the brief's verification commands yourself. A finished run and a confident message are evidence, not acceptance. Tracked work also completes [result acceptance](../ayvbrg-mode/references/progress-tracking.md#accept-results) before its dependents advance.
