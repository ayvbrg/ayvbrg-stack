---
description: "Use the genmedia CLI to search, inspect, run, and manage 1200+ fal.ai model endpoints. Trigger when the user mentions \"genmedia\", \"fal CLI\", or asks to \"search models\", \"run a model\", \"fetch schema\", \"check pricing\", \"upload to fal\", \"queue async job\", \"track request\", or any direct interaction with the fal.ai endpoint catalog. This is the foundational skill. Every other fal.ai-related skill in this repo executes its work through genmedia commands. Use `--json` whenever the output will be parsed by an agent."
globs:
alwaysApply: false
---

# genmedia

The `genmedia` skill owns this. Read `~/.agents/skills/genmedia/SKILL.md` in full
before the first `genmedia` command, and its
`references/full-reference.md` for the complete command surface.

This rule exists because the skill is gated, so Cursor cannot reach it through
skill invocation. The description above is the trigger; the skill is the content.
