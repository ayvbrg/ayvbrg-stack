---
name: handoff
description: "Use when the user or a pause workflow asks to summarize the current conversation so a fresh agent or session can continue, especially when the next session has a specified focus."
argument-hint: "What will the next session be used for?"
disable-model-invocation: true
---

# Handoff

Write a handoff document summarising the current conversation so a fresh agent can continue the work.

Follow the applicable project's issue-tracker pointer. With `provider: plans`, read [plan-spec](../plan-spec/SKILL.md) and its session-ownership reference. Save an immutable `docs/agents/handoffs/<uuid>.md` at that workspace root, using `uuidgen` for the filename. Otherwise save to the temporary directory of the user's OS. Preserve existing handoffs.

For plans, start with From, To, Date, and Why. Include the exact workspace root, plan IDs, current grants, worker IDs and hosts, live-state uncertainties, evidence links, and the first resume action. Send the path to a named successor's inbox when one exists. A handoff records ownership transfer intent; recovery must reconcile active workers before taking over.

Include a "suggested skills" section in the document, naming which skills the next agent should run.

Do not duplicate content already captured in other artifacts (specs, plans, ADRs, issues, commits, diffs). Reference them by path or URL instead.

Redact any sensitive information, such as API keys, passwords, or personally identifiable information.

If the user passed arguments, treat them as a description of what the next session will focus on and tailor the doc accordingly.
