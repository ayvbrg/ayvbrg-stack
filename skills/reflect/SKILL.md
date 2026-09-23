---
name: reflect
description: Spawn three parallel review subagents over the active transcript, surface learnings, and route each to a concrete edit on an existing skill. Use when the user says reflect.
---

# Reflect

Dispatch subagents through [Delegate](../delegate/SKILL.md), using the [shared model table](../ayvbrg-mode/references/delegates.md). Preserve the roles and counts below while using the current harness's tool schema.

Mine the current conversation for durable learnings, then route them into skill edits.

## When to invoke

Invoke when the user says "reflect" or "/reflect". Skip when the conversation is trivial, off-topic, or already covered by an existing skill the parent followed correctly. One-offs are not learnings.

## Process

### 1. Locate the active transcript

The parent locates its own transcript through the [transcript rule](../../rules/transcripts.md), scoped to the current app and workspace. Inspect session metadata and the opening user message using that harness's schema. Do not assume Cursor's `message.content[0].text` schema for other harnesses. If no path resolves, write a tight digest of the session and pass that instead.

### 2. Spawn three reviewers in parallel

Launch three ordinary delegates together with an explicit model on each. Reviewers need MCP access for context lookups (tickets, chat threads, observability traces referenced in the transcript). Keep the required MCPs available while enforcing the assigned read-only scope.

| Lens | `model` | Prompt template |
|---|---|---|
| Judgment | the `reflect judgment` selection from the shared table | `references/judgment-reviewer.md` |
| Tooling | the `reflect tooling` selection from the shared table | `references/tooling-reviewer.md` |
| Divergent | the `reflect divergent` selection from the shared table | `references/divergent-reviewer.md` |

Pass each template verbatim, substituting the transcript path or digest where marked. Reviewers return findings in the delegate result.

### 3. Synthesize

One ordinary delegate using the `reflect synthesizer` selection in the shared table. The synthesizer's quality check includes spot-verifying citations, which can require MCP access. Keep the required MCPs available while enforcing the assigned read-only scope. Use `references/synthesizer.md` verbatim, with each reviewer's full output inlined where marked. The synthesizer returns a structured Accepted / Rejected / Backlog list.

### 4. Structural enforcement check

Sanity-check the synthesizer's Accepted list. For any item that would be enforced more reliably by a lint rule, script, metadata flag, or runtime check, move it from Accepted to Backlog. See the **encode-lessons-in-structure** principle skill.

### 5. Apply

Present the synthesizer's full Accepted/Rejected/Backlog output to the user. If the user already authorized edits within a defined scope, apply Accepted items within that scope. Otherwise, wait for the user to pick which subset to apply and redirect routings. Do not treat a request to reflect as permission to edit skills.

File Backlog items to the configured tracker when tracker updates are authorized; otherwise include them in the report.

For each approved Accepted item, follow the Routing field exactly:

- Trivial existing-skill edit (a one-line bullet, a tightened sentence, a stale fact corrected): parent does directly.
- Substantive existing-skill edit (a new section, a new pattern table, more than ~10 lines): hand to the installed `skill-creator` skill and run its draft / test / iterate loop.
- `tune description: <skill path>` (the skill exists but didn't trigger when it should have): hand to `skill-creator` and run its description-optimization loop.
- `new skill via skill-creator: <kebab-name>`: hand creation to `skill-creator`. Do not invent the shape ad hoc.

If your environment ships a SKILL.md validator, run it on every touched skill before declaring done. Skip this step if it doesn't.

### 6. Summarize for the user

Short list, no preamble:

- Edits applied: `<skill path>`. What changed, one line each.
- New skills created: `<skill path>`. One line each (rare).
- Backlog filed to the devex tracker: `<issue title>` (`<tags>`). One line each.
- Dropped: one line per rejected finding + reason from the synthesizer.
