---
name: reflect
description: "Use when the user asks to reflect on a coding session, improve skills or the agent environment from its lessons, or review recurring corrections. Use current conversation context unless a history search is explicitly requested."
disable-model-invocation: true
---

# Reflect

Mine the current conversation for durable improvements to skills and the agent environment.

## Process

### 1. Prepare the session context

Prepare a compact digest from the conversation context already available in the session. If the user explicitly requests recall or a history search, read the [transcript rule](../../rules/transcripts.md) before retrieving stored history. Give reviewers the digest or authorized transcript and its access boundaries.

### 2. Start two reviewers

Read [Delegate roles](../ayvbrg-mode/references/delegates.md). Start these read-only reviewers together:

- **Reflect judgment reviewer** role with the [judgment reviewer brief](references/judgment-reviewer.md).
- **Reflect tooling reviewer** role with the [tooling reviewer brief](references/tooling-reviewer.md).

Give both reviewers the same sources, projects, and read-only scope. Follow the [transcript rule](../../rules/transcripts.md) for stored history. Include relevant local instruction files. Reviewers return leads outside the task scope to the parent. The parent applies edits.

### 3. Synthesize

Dispatch one read-only **Reflect synthesizer** with the [synthesizer brief](references/synthesizer.md), both complete reviews, and the same access scope. It returns severity-ordered Accepted and Backlog lists, a Rejected list with reasons, and spot-checked citations.

### 4. Apply the requested scope

Present the complete synthesis, including proposed edits and backlog tickets. Accepted means recommended by the review. For a review or proposal-only request, leave every item proposed. For a request to improve or fix the named skills or agent environment, apply validated in-scope edits without another selection round. Preserve the actual request as the source; do not describe reviewer acceptance as user approval.

Move a finding to Backlog when a lint, script, metadata flag, or runtime check would enforce it better than prose. File backlog items only when the request includes the team's devex tracker. Leave the rest as proposals in the synthesis.

Route in-scope edits:

- Make a trivial existing-file edit directly.
- For substantive agent instructions, new skills, or description tuning, run [Writing for agents](../writing-for-agents/SKILL.md).

Run the repository's skill validator when one exists.

### 5. Report

List applied edits, new checks, filed backlog items, proposals left unapplied or unfiled, and rejected findings with their reasons.
