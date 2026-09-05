---
description: How to resolve and run explicitly requested skills and applicable workflow calls.
globs:
alwaysApply: true
---

# Skill dispatch

Run a skill when the user explicitly requests it or an active workflow instructs you to run it and its condition applies. Examples, comparisons, and reference links provide context. A mention alone does not invoke a skill.

1. Resolve the skill from the explicit path in the current request, the active skill catalog, the workspace's `.agents/skills/<name>/SKILL.md`, or `~/.agents/skills/<name>/SKILL.md`, in that order.
2. When the read tool supports internal skill URLs, read `skill://<name>` in full and resolve required references under `skill://<name>/`.
3. Otherwise, use the harness's native skill invocation when it is available to the model.
4. Otherwise, read the resolved `SKILL.md` in full, then read every reference it requires. Execute its steps with the harness's native tools. Apply this rule recursively when that skill instructs you to run another skill and its condition applies.
5. Follow the selected skill's direct delegation instructions. It either names a delegate role or model, dispatched through the [delegate skill](../skills/delegate/SKILL.md), or tells you to spawn a current-harness subagent. The delegate skill owns runner selection and fallback policy.
6. Finish the named skill's outputs and completion criteria. Missing native invocation activates manual dispatch. It never makes the workflow optional.

If the skill file or an underlying capability remains unavailable after these fallbacks, name the exact blocker and leave the workflow incomplete.
