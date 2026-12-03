---
description: Global agent behavior for every repository
alwaysApply: true
---

# Global agent instructions

These are defaults for every repository. Applicable repository instructions override them within their scope. Explicit user instructions take precedence over both.

Treat project documentation as context unless an applicable instruction makes it authoritative.

Read each linked rule when its condition matches the task.

- [Autonomous execution](~/.agents/skills/principle-never-block-on-the-human/SKILL.md): when carrying out requested work or deciding whether to pause.
- [Worktrees](~/.agents/rules/worktrees.md): before creating, assigning, or cleaning up worktrees.
- [Opening a PR](~/.agents/skills/ayvbrg-mode/playbooks/opening-a-pr.md): when completing repository implementation work.
- [Browser tools](~/.agents/skills/ayvbrg-mode/references/browser-tools.md): before browser automation or browser-based verification.
- [Access production data](~/.agents/skills/access-production-data/SKILL.md): before database or telemetry queries, production flag changes, or migrations.
- [Python](~/.agents/rules/python.md): before running Python.
- [Python coding patterns](~/.agents/rules/python-coding-patterns.md): before writing or reviewing Python.
- [Shell commands](~/.agents/rules/shell-commands.md): before writing a command that deletes files or directories.
- [File PR](~/.agents/skills/file-pr/SKILL.md): before filing a pull request.
- [Leaving PR comments](~/.agents/skills/leaving-pr-comments/SKILL.md): before posting a GitHub comment, reply, or review, or closing review threads.
- [Transcripts](~/.agents/rules/transcripts.md): before reading agent chat history.
- [Skill dispatch](~/.agents/rules/skills.md): before following an instruction to run another skill, or using a skill without native invocation.
