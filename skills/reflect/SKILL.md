---
name: reflect
description: "Review a coding session and route durable lessons to skills or checks."
disable-model-invocation: true
---

# Reflect

Mine the current conversation for durable improvements to skills and the agent environment.

## Process

### 1. Locate the transcript

Resolve the active transcript through `~/.agents/rules/transcripts.md`. Scope it to the active workspace and match the current conversation. If no transcript resolves, pass a compact session digest instead.

### 2. Start two reviewers

Read delegate specifications from `../ayvbrg-mode/references/delegates.md`. Start these read-only reviewers together:

- Prose and judgment role with `references/judgment-reviewer.md`.
- Heavy reasoning role with `references/tooling-reviewer.md`.

Give both source tools for cited context. The parent applies edits.

### 3. Synthesize

Dispatch one read-only Heavy reasoning synthesizer with `references/synthesizer.md` and both complete reviews. It returns severity-ordered Accepted and Backlog lists, a Rejected list with reasons, and spot-checked citations.

### 4. Get approval and apply

Present the complete synthesis before editing. The user selects the Accepted items to apply.

Move a finding to Backlog when a lint, script, metadata flag, or runtime check would enforce it better than prose. File Backlog items in the team's devex tracker.

Route approved edits:

- Make a trivial existing-file edit directly.
- For substantive agent instructions, run the **writing-for-agents** skill.
- For new skills or description tuning, run the **writing-for-agents** skill.

Run the repository's skill validator when one exists.

### 5. Report

List edits, new checks, filed backlog items, and rejected findings with their reasons.
