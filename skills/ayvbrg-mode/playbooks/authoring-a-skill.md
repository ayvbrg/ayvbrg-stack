### Authoring or modifying a skill

**You own the skill's voice.**

1. Read [Writing for agents](../../writing-for-agents/SKILL.md) and its skill-mechanics reference. Use **Skill Creator** from the active harness catalog to draft, revise, and evaluate the package. For a Codex target, read **OpenAI Docs** for current discovery and metadata requirements. Resolve these skills through [Skill dispatch](../../../rules/skills.md); a Claude-only target does not require Codex system paths.
2. Validate the skill: frontmatter has `name` and `description`, referenced files exist, cross-skill links resolve.
3. Test cases if structural. Skip if subjective.
4. Run **Opening a PR**.

When in doubt, delete. Keep only prose that changes a decision. Tell it to do the thing and skip the reason. Explain only when the rule is confusing without one. Match tone to scope. Point at structural sources (types, READMEs, config) per the **encode-lessons-in-structure** principle skill. Delegate to other skills by path. Don't restate. A workflow you keep hitting but isn't captured → propose a new skill.

**Reply:** summary of the skill, key design decisions, validation notes.
