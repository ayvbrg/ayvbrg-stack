---
description: Global agent behavior for every repository
alwaysApply: true
---

# AGENTS.md

A map, not a manual. Each rule below lives in one file under `~/.agents/rules/`;
read the one whose condition fires.

**A workspace rule always overrides a global one. When this file and the repo's
own AGENTS.md, CLAUDE.md, or `docs/` conflict, the repo wins.**

- [Python](~/.agents/rules/python.md) — before running Python
- [Research](~/.agents/rules/research.md) — before recording a finding from
  outside the working repo
- [Connectors](~/.agents/rules/connectors.md) — before reaching for Slack or
  Notion
- [Communication](~/.agents/rules/communication.md) — before any GitHub write,
  or any message that leaves this session for another human
- [Transcripts](~/.agents/rules/transcripts.md) — before reading this machine's
  agent chat history
- [Skill dispatch](~/.agents/rules/skills.md). Read before following an
  instruction to call a skill, or when the harness has no Skill tool

The Model routes section below is rendered from `~/.agents/rules/models.md` at
deploy time; edit that file, not this section.
