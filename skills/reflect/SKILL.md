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

- Prose and judgment role with the [judgment reviewer brief](references/judgment-reviewer.md).
- Heavy reasoning role with the [tooling reviewer brief](references/tooling-reviewer.md).

Give both reviewers the same access scope: authorized sources, services, apps, projects, and read-only actions under [Authorization](../../rules/authorization.md) and the [transcript rule](../../rules/transcripts.md). Include relevant local instruction files. Tool availability or a citation does not expand that scope. Reviewers return leads outside it to the parent. The parent applies edits.

### 3. Synthesize

Dispatch one read-only Heavy reasoning synthesizer with the [synthesizer brief](references/synthesizer.md), both complete reviews, and the same access scope. It returns severity-ordered Accepted and Backlog lists, a Rejected list with reasons, and spot-checked citations.

### 4. Get approval and apply

Present the complete synthesis, including proposed edits and backlog tickets, before acting. Accepted means recommended by the review, not approved by the user. The user selects which edits to apply and which backlog tickets to file. Reuse explicit authorization that already covers the specific items and actions under [Authorization](../../rules/authorization.md).

Move a finding to Backlog when a lint, script, metadata flag, or runtime check would enforce it better than prose. File only selected or explicitly authorized items in the team's devex tracker. Leave the rest as proposals in the synthesis.

Route approved edits:

- Make a trivial existing-file edit directly.
- For substantive agent instructions, new skills, or description tuning, run [Writing for agents](../writing-for-agents/SKILL.md).

Run the repository's skill validator when one exists.

### 5. Report

List applied edits, new checks, filed backlog items, proposals left unapplied or unfiled, and rejected findings with their reasons.
