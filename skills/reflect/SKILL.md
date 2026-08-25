---
name: reflect
description: "Mine this session for durable learnings through parallel reviewers, then route each accepted one to a concrete skill edit. Use for /reflect or 'reflect on this'."
disable-model-invocation: true
---

# Reflect

Mine the current session for durable learnings, then route them into skill edits.

Model selection comes from `docs/agents/models.md`, written by `/setup-ayvbrg-stack`. This skill uses `reflect tooling` and `reflect judgment, divergent, synthesizer`. A missing route inherits the parent model.

## When to invoke

- The user said "reflect".
- A complex task just landed cleanly and the recipe is worth keeping.
- You hit dead ends, found the working path, and the path generalizes.
- The user corrected your approach mid-task.
- A nontrivial workflow emerged that nothing captures yet.

Skip a trivial or off-topic session, and skip one already covered by a skill you followed correctly. A one-off is not a learning.

## Process

### 1. Locate the session

Each runtime's CLI skill owns where it keeps history and how the records are shaped: `~/.agents/skills/claude-code-cli/SKILL.md`, `codex-cli`, and `opencode-cli`. Sessions run to gigabytes, so route the reading to subagents and keep summaries in the main thread, per `principle-guard-the-context-window`, and split the range into slices mined in parallel, per `dispatching-parallel-agents`. A pattern in one slice is noise; a pattern in two or more, across two or more runtimes, is a finding. Scope the search to the current project.

When no transcript resolves, write a tight digest of the session yourself and pass that to the reviewers instead. The reviewers need the record, not the file.

### 2. Spawn three reviewers in parallel

One batch, three reviewers, by calling the Skill tool with `dispatching-parallel-agents`. Each reads the transcript or digest and returns findings. They do not write files, because you apply every edit yourself.

| Lens | Prompt template |
|---|---|
| Judgment | [`references/judgment-reviewer.md`](references/judgment-reviewer.md) |
| Tooling | [`references/tooling-reviewer.md`](references/tooling-reviewer.md) |
| Divergent | [`references/divergent-reviewer.md`](references/divergent-reviewer.md) |

Pass each template verbatim, substituting the transcript path or digest where marked. Run the tooling lens on `reflect tooling`. Run the judgment and divergent lenses on `reflect judgment, divergent, synthesizer`.

Reviewers need whatever context lookups the session referenced, so a read-only mode that strips tool access defeats the point. Forbid file writes in the prompt instead.

### 3. Synthesize

Spawn one synthesizer on `reflect judgment, divergent, synthesizer` using [`references/synthesizer.md`](references/synthesizer.md) verbatim, with each reviewer's full output inlined where marked. It returns a structured Accepted, Rejected, and Backlog list.

### 4. Structural enforcement check

Sanity-check the Accepted list. Anything a lint rule, script, metadata flag, or runtime check would enforce more reliably moves to Backlog, per **principle-encode-lessons-in-structure**. The synthesizer already applies this, and this is the last pass before edits land.

### 5. Apply

Present the full Accepted, Rejected, and Backlog output and wait for explicit approval before editing anything. A skill change affects every future session in every runtime, so nothing auto-applies.

For each approved item, follow its Routing field:

- **Trivial existing-skill edit.** A bullet, a tightened sentence, a stale fact. Do it directly.
- **Substantive existing-skill edit.** A new section, a pattern table, more than about ten lines. Run the **Authoring a skill** playbook.
- **Description not triggering.** The skill exists and did not fire when it should have. Call the Skill tool with `writing-for-agents` and sharpen the pointer wording before considering anything heavier.
- **New skill.** Run the **Authoring a skill** playbook rather than inventing the shape ad hoc.

Backlog items go to the tracker. They are not skill edits, and only the Accepted list waits on approval.

Confirm every touched skill still resolves through the symlinks and that every skill and path it names exists.

**Reply:** edits applied with one line each, new skills created, backlog filed, and one line per rejected finding with the synthesizer's reason.
