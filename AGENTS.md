---
description: Global agent behavior for every repository
alwaysApply: true
---

# Global agent instructions

These are defaults for every repository. Applicable repository instructions override them within their scope. Explicit user instructions take precedence over both.

Treat project documentation as context unless an applicable instruction makes it authoritative.

Read each linked rule when its condition matches the task.

- [Repository delivery and authorization](~/.agents/rules/authorization.md): when a task changes a repository, before database or telemetry operations, external service access, deployments, destructive actions, or asking permission.
- [Python](~/.agents/rules/python.md): before running Python.
- [Communication](~/.agents/rules/communication.md): before drafting a message for someone outside this session.
- [Transcripts](~/.agents/rules/transcripts.md): before reading agent chat history.
- [Skill dispatch](~/.agents/rules/skills.md): before following an instruction to run another skill, or using a skill without native invocation.
