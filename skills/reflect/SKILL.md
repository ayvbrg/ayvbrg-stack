---
name: reflect
description: Review a coding session with three parallel reviewers and route durable lessons to skills, agent instructions, or checks. Use for reflect, retro, or retrospective.
disable-model-invocation: true
---

# Reflect

Mine the current conversation for durable improvements to skills and the agent environment.

## When to invoke

- The user said "Call the Skill tool with `reflect`", "reflect", "retro", or "retrospective".
- A complex task (5+ tool calls) just landed cleanly and the recipe is worth keeping.
- The agent hit dead ends, found the working path, and the path generalizes.
- The user corrected the agent's approach mid-task.
- A non-trivial workflow emerged that isn't captured anywhere.

Skip when the conversation is trivial, off-topic, or already covered by an existing skill the parent followed correctly. One-offs are not learnings.

## Process

### 1. Locate the active transcript

The parent finds its own transcript before fanning out. Resolve this harness's store through `~/.agents/rules/transcripts.md` and follow its format-specific instructions. Scope the lookup to the active workspace, then match the current conversation by its opening prompt or active thread metadata. If no transcript resolves, write a tight digest of the session and pass that instead.

### 2. Spawn three reviewers in parallel

Dispatch all three reviewers in one batch. Reviewers need source tools for context lookups such as tickets, chat threads, and observability traces. Their prompts forbid writes; the parent applies edits.

| Lens | Skill and model | Access | Prompt template |
|---|---|---|---|
| Judgment | `claude-code-cli`, model `fable`, no effort override | Source tools enabled; no writes | `references/judgment-reviewer.md` |
| Tooling | `codex-cli`, model `gpt-5.6-sol`, effort `high` | Source tools enabled; no writes | `references/tooling-reviewer.md` |
| Divergent | `codex-cli`, model `gpt-5.6-sol`, effort `xhigh` | Source tools enabled; no writes | `references/divergent-reviewer.md` |

Call the Skill tool named in each row with that row's model parameters. Pass
each template verbatim, substituting the transcript path or digest where
marked. Reviewers return findings in the subagent response body.

### 3. Synthesize

Call the Skill tool with `codex-cli` to dispatch the synthesizer. Use model
`gpt-5.6-sol` with effort `high`, source tools enabled, and no write access. Its
quality check includes spot-verifying citations. Use
`references/synthesizer.md` verbatim, with each reviewer's full output inlined
where marked. The synthesizer returns a structured Accepted / Rejected /
Backlog list.

### 4. Structural enforcement check

Sanity-check the synthesizer's Accepted list. For any item that would be enforced more reliably by a lint rule, script, metadata flag, or runtime check, move it from Accepted to Backlog. The synthesizer already applies this criterion; this is a final pass before edits land. See the **encode-lessons-in-structure** principle skill.

### 5. Apply

Before applying any Accepted edit, present the synthesizer's full Accepted/Rejected/Backlog output to the user and wait for explicit approval. The user picks which subset to apply and may redirect routings. Skill and agent instruction changes affect future runs; do not auto-apply.

Backlog items file to whatever devex / backlog tracker your team uses automatically. Those are tracker submissions, not skill edits. Only the Accepted list waits for approval.

For each approved Accepted item, follow the Routing field exactly:

- Trivial edit to an existing skill, rule, or agent definition: parent does directly.
- Substantive edit to agent-read instructions: Call the Skill tool with `writing-for-agents` and run its draft / test / iterate loop.
- `tune description: <skill path>` or `tune pointer: <instruction path>`: Call the Skill tool with `writing-for-agents` and optimize the trigger or navigation pointer.
- `new skill via writing-for-agents: <kebab-name>`: Call the Skill tool with `writing-for-agents` for creation. Do not invent the shape ad hoc.

If your environment ships a SKILL.md validator, run it on every touched skill before declaring done. Skip this step if it doesn't.

### 6. Summarize for the user

Short list, no preamble:

- Edits applied: `<skill path>`. What changed, one line each.
- Agent instructions updated: `<path>`. What changed, one line each.
- New skills created: `<skill path>`. One line each (rare).
- Checks, tools, or access filed to the devex tracker: `<issue title>` (`<tags>`). One line each.
- Dropped: one line per rejected finding + reason from the synthesizer.
