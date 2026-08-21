### Authoring a skill

**Everything under `dotfiles/config/agents` is live for every runtime the moment you save it.** `config/agents/skills` is an out-of-store symlink at `~/.agents/skills` and `~/.claude/skills`, so there is no rebuild between your edit and the next session reading it. A wrong line ships everywhere at once.

1. Read the **writing-for-agents** skill in full, and `writing-for-agents/SKILL-MECHANICS.md` when the document is a skill rather than an AGENTS.md.
2. Decide invocation first; gate the skill unless an agent or another skill must reach it on its own. The skills context budget is finite. When descriptions start truncating, move rarely fired skills to user-invoked instead of shortening every description.
3. Place each piece on the ladder. A playbook that fires for one task shape goes behind a pointer.
4. End every step on a checkable completion criterion.
5. Phrase the target behavior, and pair any remaining ban with it.
6. Delete every sentence that fails the no-op test.
7. Add `agents/openai.yaml` beside `SKILL.md` with `interface.display_name` and `interface.short_description`. Set `policy.allow_implicit_invocation: false` to match a `disable-model-invocation: true` frontmatter, so the two do not disagree.
8. Run the **unslop** skill over the whole file, then read it once as the agent will. Contradictions between two sections are the defect this catches, and they are invisible while you are writing.
9. Verify the reach rather than assuming it. Confirm the file resolves through the symlink, and confirm every skill and path the document names actually exists. A pointer to a skill you do not have installed fails silently.
10. Editing `config/agents/AGENTS.md` puts the change in front of every runtime on every turn. Weigh each added line against that, and check it still reads correctly from Claude, Codex, OpenCode, and Cursor, which each read it through a different link.
11. Run **Opening a PR** when the change lives in a repository.

**Reply.** What the document now makes the agent do differently, the invocation choice and why, what you deleted, and which runtimes you confirmed pick it up.
