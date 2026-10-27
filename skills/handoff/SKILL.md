---
disable-model-invocation: true
name: handoff
description: "Use when the user or a pause workflow asks to summarize the current conversation so a fresh agent or session can continue, especially when the next session has a specified focus."
---

# Handoff

Write a handoff document summarising the current conversation so a fresh agent can continue the work.

Use the workspace tracker's handoff path and record naming. For the local tracker, write `.plans/handoffs/<timestamp>-<session-id>-<slug>.md` and index it in `.plans/handoffs/README.md`. Include From, To when known, Date, Why, active plan IDs, workspace, branch, task scope, completed checks, unresolved work, active worker handles, and the first resume action. Without a configured tracker, use a unique file in the operating system's temporary directory. Preserve earlier handoffs.

Include a "suggested skills" section in the document, naming which skills the next agent should run.

Do not duplicate content already captured in other artifacts (specs, plans, ADRs, issues, commits, diffs). Reference them by path or URL instead.

Redact any sensitive information, such as API keys, passwords, or personally identifiable information.

If the user passed arguments, treat them as a description of what the next session will focus on and tailor the doc accordingly.
