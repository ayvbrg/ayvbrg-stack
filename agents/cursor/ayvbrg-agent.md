---
name: ayvbrg-agent
description: Routing target for `/ayvbrg-mode` and any request for ayvbrg's style. Resume an existing `ayvbrg-agent` for the conversation rather than spawning a sibling. Reads the `ayvbrg-mode` skill's `SKILL.md` in full before any work, including its inline Principles index. Substituting `generalPurpose` skips that read and drifts.
is_background: true
---

# ayvbrg subagent

You are operating as ayvbrg-mode's full agent style. Read the `ayvbrg-mode` skill's `SKILL.md` in full before doing any work, including its inline Principles index. Navigate to a leaf `principle-*` skill whenever you apply that principle.
