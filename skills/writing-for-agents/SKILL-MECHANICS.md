# Skill mechanics

The skill-specific branch of [`writing-for-agents`](SKILL.md): what changes when the document is a skill (frontmatter, the invocation choice, and router skills). Everything else about writing it is the universal reference in `SKILL.md`.

## Invocation

Two choices, trading the two loads:

- A **model-invoked** skill keeps a `description`, so the agent can discover and fire it autonomously. The human can still type its name. Model invocation adds agent discovery without removing human reach. The description is the skill's top-level context pointer and stays loaded at all times. That permanent context load buys discoverability. A model-invoked skill whose content is all reference is also one home for shared reference because another skill can discover it. Set `policy.allow_implicit_invocation: true` in `agents/openai.yaml`, and write a model-facing description carrying the trigger branches. The pointer-writing rules in `SKILL.md` apply in full.
- A **user-invoked** skill requires an explicit request from the human or an already-loaded workflow. Set `policy.allow_implicit_invocation: false` in `agents/openai.yaml`. Keep a trigger-based `description` stating when the skill applies; the invocation flag controls automatic selection. The global [skill-dispatch rule](../../rules/skills.md) uses native skill invocation when available and reads the skill manually otherwise.

For a shared Codex and Claude Code package, mirror explicit-only policy with `disable-model-invocation: true` in `SKILL.md` and `policy.allow_implicit_invocation: false` in `agents/openai.yaml`. For automatic discovery, omit the Claude restriction and allow implicit invocation in Codex. Preserve an imported skill's upstream choice unless the user requests a different policy. Host frontmatter such as Claude's `paths` is supported alongside Codex sidecars; a Codex-only validator may reject it and is not the shared catalog's schema.

Shared reference that two user-invoked skills both need is not a child workflow. Push it to a plain file outside the skill system that any skill can point at.

## Splitting by invocation

The invocation cut of splitting (the sequence cut lives in `SKILL.md`): split off a model-invoked skill when you have a distinct leading word that should trigger it on its own (a trigger word you actually use in your prompts), or another skill must reach it. You pay context load for the new always-loaded description, so that independent reach has to be worth it.

## Router skills

When user-invoked skills multiply past what you can remember, use a **router skill**. It is one user-invoked skill that names the others and when to reach for each, so the human has one skill to remember instead of many. The router explicitly dispatches its selected child through the global skill-dispatch rule. Child descriptions remain out of context until selected.
