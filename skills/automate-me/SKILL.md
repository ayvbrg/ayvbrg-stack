---
name: automate-me
description: "Draft or revise the personal -mode skill from mined session history and direct questions. Use for /automate-me, 'create or refresh my mode skill', or capturing working conventions into a skill."
disable-model-invocation: true
---

# Automate me

Turn the user's working conventions into a skill agents follow. The output is one `-mode` skill.

This sequences three things rather than replacing them. A mining pass over session history, the **writing-for-agents** skill for authoring, and the **unslop** skill for prose.

## Flow

### 0. Check for an existing mode skill

Look for `~/.agents/skills/*-mode/SKILL.md`. When one exists, confirm intent before touching it.

- **Update** is the default for a repeat run.
- **Start fresh** is rare. Ask why first.

Update mode changes the rest of the flow. Step 1 mines only history since the skill last changed, from `git log -1 --format=%cI <path>`. Step 2 asks what has changed or is missing rather than what to capture from zero. Step 4 edits in place, preserving sections the user has not contradicted, revising the ones with new evidence, and adding a section only for a genuinely new rule.

### 1. Mine the history

Each runtime's CLI skill owns where it keeps history and how the records are shaped: `~/.agents/skills/claude-code-cli/SKILL.md`, `codex-cli`, and `opencode-cli`. Sessions run to gigabytes, so route the reading to subagents and keep summaries in the main thread, per `principle-guard-the-context-window`, and split the range into slices mined in parallel, per `dispatching-parallel-agents`. A pattern in one slice is noise; a pattern in two or more, across two or more runtimes, is a finding.

Split the range into slices and mine them in parallel by calling the Skill tool with `dispatching-parallel-agents`. Each miner reads its slice, hunts the signals below, and returns a short structured list with evidence pointers. Keep the bulk out of the main thread, per **principle-guard-the-context-window**.

Signals worth hunting:

- **Response preferences.** Length, tone, format, and any "dumb it down" correction.
- **Corrections.** The highest-signal category by far. What the user pushed back on, and what they asked for instead.
- **Delegation habits.** Subagents, parallelism, which runtime for which work.
- **Verification posture.** What "done" means. A unit test, a live repro, a demo they drive themselves.
- **Code and prose discipline.** Style, principles cited, tools that enforce it.
- **Process conventions.** Worktrees, commits, pull requests, handoffs, cleanup.
- **Meta preferences.** Fixing a skill mid-task, proposing new ones.

Cross-check before elevating anything. A pattern in one slice is noise. A pattern in two or more slices, across two or more runtimes, is a finding.

### 2. Ask the user directly

Mining misses intent that has not come up yet. Ask with structured multi-choice rather than making them type from scratch. Lower cognitive load, higher hit rate.

Two rounds and one open question is usually enough. Start broad on which areas matter, follow up with specific options inside the selected areas, then one free-form question for whatever the options missed. Put the mined findings in front of them first, so they are reacting to evidence rather than recalling from memory.

### 3. Cluster the findings

Group the combined signals into sections. Use only what applies:

- **Response style.** Length, tone, format.
- **Autonomy.** What proceeds without asking, and what always pauses.
- **Understand first.** Which skills to reach for when scoping or investigating.
- **Subagents.** Fan-out defaults, work-to-runtime routing, isolation.
- **Prose and code discipline.** Principles, style, the tools that enforce them.
- **Review and verify.** Repro posture, what counts as proof.
- **Process.** Worktrees, commits, pull requests, cleanup.
- **Skills.** Authoring habits, fix-the-skill-first, proposing new ones.

An existing `-mode` skill shows the shape and the granularity. Read it for that, not for its content, because the rules are not the same rules.

### 4. Draft the skill

Call the Skill tool with `writing-for-agents` to author it, and read its `SKILL-MECHANICS.md` for the invocation choice.

- **Path.** `dotfiles/config/agents/skills/<handle>-mode/SKILL.md`, which the next `./bootstrap.sh --apply` activates in every runtime.
- **Handle.** The user's chosen identifier.
- **Frontmatter.** `disable-model-invocation: true` by default. A mode skill is heavy and opinionated, so it applies when the user invokes it rather than auto-triggering on a description match. That also makes the description human-facing, so it is a one-line summary with the trigger list stripped.
- **Companion.** `agents/openai.yaml` with `policy.allow_implicit_invocation: false` to match.
- **Playbooks.** A task shape that only fires sometimes goes behind a pointer in `playbooks/`, not inline.

### 5. Iterate on the prose

Call the Skill tool with `unslop` and run it over every line. Show the draft and take feedback, and expect several rounds. Cut hard, because a mode skill is not a manual.

### 6. Land it

Follow whatever the user asked for. Absent an instruction, work in a worktree off main and open a pull request so the whole thing is reviewable as one diff.

## Guardrails

- **Don't overfit to one conversation.** A preference stated once and contradicted later is noise. Require several instances.
- **Don't be clever.** Restating another skill's contents, inventing metaphors, or writing poetic prose for an agent reader is cost with no benefit. Keep it operational.
- **Reference, don't inline.** Other skills appear as path references, never as pasted excerpts. This is the rule most often broken, and each violation is a second copy that drifts.
- **Keep sections minimal.** A section earns its place with a specific non-default rule. "Communicate clearly" is not one. "Short paragraphs. Tables when comparing options. Bullets only when the items are genuinely parallel." is.
- **Name conventions generic.** Write "the user" in imperatives rather than a first name, because someone else may read or adopt it.
- **Don't force symmetry.** No process rules worth writing down means no Process section. Sparse is fine. Bloated is not.

## Evaluation

A mode skill is subjective output, so a benchmark loop buys nothing. Check it with the user. Does it read like them, and did it miss anything. Then ship.

Tighten the description only if the trigger turns out to misfire in practice.

## When not to use

- A task-specific skill rather than working conventions. Call the Skill tool with `writing-for-agents` directly.
- One narrow workflow, like how the user writes commit messages. That is an ordinary skill, not a mode.
