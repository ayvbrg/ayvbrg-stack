---
name: reflect
description: "Mine this session for durable learnings through parallel reviewers, then route each accepted one to a concrete skill edit. Use for /reflect or 'reflect on this'."
disable-model-invocation: true
---

# Reflect

Mine the current session for durable learnings, then route them into skill edits.

## When to invoke

- The user said "reflect".
- A complex task just landed cleanly and the recipe is worth keeping.
- You hit dead ends, found the working path, and the path generalizes.
- The user corrected your approach mid-task.
- A nontrivial workflow emerged that nothing captures yet.

Skip a trivial or off-topic session, and skip one already covered by a skill you followed correctly. A one-off is not a learning.

## Process

### 1. Locate the session

Read `~/.agents/skills/TRANSCRIPTS.md` for where this runtime keeps its history and how the records are shaped. Scope the search to the current project.

When no transcript resolves, write a tight digest of the session yourself and pass that to the reviewers instead. The reviewers need the record, not the file.

### 2. Spawn three reviewers in parallel

One batch, three reviewers, per the **dispatching-parallel-agents** skill. Each reads the transcript or digest and returns findings. They do not write files, because you apply every edit yourself.

| Lens | Prompt template |
|---|---|
| Judgment | [`references/judgment-reviewer.md`](references/judgment-reviewer.md) |
| Tooling | [`references/tooling-reviewer.md`](references/tooling-reviewer.md) |
| Divergent | [`references/divergent-reviewer.md`](references/divergent-reviewer.md) |

Pass each template verbatim, substituting the transcript path or digest where marked. Put the judgment and divergent lenses on your strongest reasoning model and the tooling lens on your strongest instruction-following one.

Reviewers need whatever context lookups the session referenced, so a read-only mode that strips tool access defeats the point. Forbid file writes in the prompt instead.

### 3. Synthesize

One synthesizer using [`references/synthesizer.md`](references/synthesizer.md) verbatim, with each reviewer's full output inlined where marked. It returns a structured Accepted, Rejected, and Backlog list.

### 4. Structural enforcement check

Sanity-check the Accepted list. Anything a lint rule, script, metadata flag, or runtime check would enforce more reliably moves to Backlog, per **principle-encode-lessons-in-structure**. The synthesizer already applies this, and this is the last pass before edits land.

### 5. Apply

Present the full Accepted, Rejected, and Backlog output and wait for explicit approval before editing anything. A skill change affects every future session in every runtime, so nothing auto-applies.

For each approved item, follow its Routing field:

- **Trivial existing-skill edit.** A bullet, a tightened sentence, a stale fact. Do it directly.
- **Substantive existing-skill edit.** A new section, a pattern table, more than about ten lines. Run the **Authoring a skill** playbook.
- **Description not triggering.** The skill exists and did not fire when it should have. Sharpen the pointer wording per the **writing-for-agents** skill before considering anything heavier.
- **New skill.** Run the **Authoring a skill** playbook rather than inventing the shape ad hoc.

Backlog items go to the tracker. They are not skill edits, and only the Accepted list waits on approval.

Confirm every touched skill still resolves through the symlinks and that every skill and path it names exists.

**Reply:** edits applied with one line each, new skills created, backlog filed, and one line per rejected finding with the synthesizer's reason.
