---
name: handoff
description: "Use when the user or a pause workflow asks to summarize the current conversation so a fresh agent or session can continue, especially when the next session has a specified focus."
argument-hint: "What will the next session be used for?"
disable-model-invocation: true
---

# Handoff

Write a handoff document summarising the current conversation so a fresh agent can continue the work.

Save the handoff to the project's documented handoff location, or the operating system's temporary directory when none is configured. Use `uuidgen` for a unique filename and preserve existing handoffs. Include the workspace, branch, task scope, completed checks, unresolved work, any active worker IDs, and the first resume action.

Include a "suggested skills" section in the document, naming which skills the next agent should run.

Do not duplicate content already captured in other artifacts (specs, plans, ADRs, issues, commits, diffs). Reference them by path or URL instead.

Redact any sensitive information, such as API keys, passwords, or personally identifiable information.

If the user passed arguments, treat them as a description of what the next session will focus on and tailor the doc accordingly.
