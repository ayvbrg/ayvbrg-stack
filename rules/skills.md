---
description: Required dispatch and manual fallback for every named skill call
globs:
alwaysApply: false
---

# Skill dispatch

A named skill is a required workflow. The harness only chooses how it starts.

1. Resolve the skill from the explicit path in the current request, the active
   skill catalog, the workspace's `.agents/skills/<name>/SKILL.md`, or
   `~/.agents/skills/<name>/SKILL.md`, in that order.
2. Use the harness's Skill tool when it can invoke the resolved skill.
3. Otherwise, read the resolved `SKILL.md` in full, then read every reference it
   requires. Execute its steps with the harness's native tools. Apply this rule
   recursively when that skill names another skill.
4. Follow the selected skill's direct delegation instructions. It either names
   a CLI skill and its model parameters or tells you to spawn a current-harness
   subagent. If a named CLI, SDK, authentication method, or model is unavailable
   before work starts, spawn a current-harness subagent without a model override
   and preserve the requested runner count. Once a delegate starts, surface its
   failure instead of replacing it.
5. Finish the named skill's outputs and completion criteria. A missing Skill
   tool activates manual dispatch. It never makes the workflow optional.

If the skill file or an underlying capability remains unavailable after these
fallbacks, name the exact blocker and leave the workflow incomplete.
