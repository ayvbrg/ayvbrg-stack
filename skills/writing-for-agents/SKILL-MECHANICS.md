# Skill mechanics

The skill-specific branch of [`writing-for-agents`](SKILL.md): frontmatter, the invocation choice, and router skills. Everything else is in `SKILL.md`.

## Invocation

Two choices, trading the two loads:

- A **model-invoked** skill keeps a `description`, so the agent and other skills can fire it; the human can still type its name. The description is the skill's top-level context pointer, always loaded: permanent context load for discoverability. An all-reference model-invoked skill is also a home for shared reference, since any skill can invoke it. Mechanics: omit `disable-model-invocation` and write a model-facing description carrying the trigger branches, per the pointer rules in `SKILL.md`.
- A **user-invoked** skill is reachable only by the human typing its name, never by the agent or another skill. Zero context load, but it spends cognitive load: you must remember it exists. Mechanics: set `disable-model-invocation: true`; the `description` becomes a human-facing one-line summary with no trigger list.

Pick model-invocation only when the agent or another skill must reach the skill on its own; otherwise make it user-invoked and pay no context load.

Shared reference that two user-invoked skills both need can live in neither, since neither can fire the other. Put it in a plain file outside the skill system: external reference any skill can point at.

## Splitting by invocation

The invocation cut of splitting (the sequence cut is in `SKILL.md`): split off a model-invoked skill when a distinct leading word you actually use in prompts should trigger it on its own, or another skill must reach it. The new always-loaded description costs context load, so that independent reach must be worth it.

## Router skills

When user-invoked skills multiply past what you can remember, a **router skill** cures that cognitive load: one user-invoked skill naming the others and when to reach for each, so the human remembers one skill instead of many. It can only hint, never fire them, since nothing but the human can reach a user-invoked skill.
