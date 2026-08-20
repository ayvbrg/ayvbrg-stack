### Authoring a skill

**Everything under `dotfiles/config/agents` is live for every runtime the moment you save it.** `config/agents/skills` is an out-of-store symlink at `~/.agents/skills` and `~/.claude/skills`, so there is no rebuild between your edit and the next session reading it. A wrong line ships everywhere at once.

1. Read the **writing-for-agents** skill in full, and `writing-for-agents/SKILL-MECHANICS.md` when the document is a skill rather than an AGENTS.md.
2. Decide the invocation before the prose, because it decides who can reach the document.
   - **Model-invoked** keeps a `description` with its trigger branches. The agent fires it on its own and other skills can reach it. You pay its description as permanent context load in every session.
   - **User-invoked** sets `disable-model-invocation: true`. Zero context load, and only you can fire it by typing its name. Nothing else reaches it, including this mode, so anything that must reach it does so by reading `~/.agents/skills/<name>/SKILL.md` as a file.
   - The skills context budget is finite. When descriptions start getting truncated, the fix is moving rarely-fired skills to user-invoked rather than shortening every description.
3. Write the steps and the reference, and put each piece at the right rung. In-file steps for what the agent does in order. In-file reference for what it consults on demand. A separate file behind a pointer for what only some branches reach. A playbook that only fires for one task shape belongs behind a pointer.
4. End every step on a completion criterion the agent can check. "Every modified site accounted for" is checkable and demanding. "Understanding reached" invites the agent to declare done early.
5. Prompt the positive. Steering by prohibition drags the forbidden behavior into context and makes it more available, so state the target behavior instead. Keep a ban only as a hard guardrail you cannot phrase positively, and pair it with the positive target.
6. Hunt no-ops line by line. An instruction the model already follows by default pays context and buys nothing. When a sentence fails that test, delete the whole sentence.
7. Add `agents/openai.yaml` beside `SKILL.md` with `interface.display_name` and `interface.short_description`. Set `policy.allow_implicit_invocation: false` to match a `disable-model-invocation: true` frontmatter, so the two do not disagree.
8. Run the **unslop** skill over the whole file, then read it once as the agent will. Contradictions between two sections are the defect this catches, and they are invisible while you are writing.
9. Verify the reach rather than assuming it. Confirm the file resolves through the symlink, and confirm every skill and path the document names actually exists. A pointer to a skill you do not have installed fails silently.
10. Editing `config/agents/AGENTS.md` puts the change in front of every runtime on every turn. Weigh each added line against that, and check it still reads correctly from Claude, Codex, pi, opencode, and Cursor, which each read it through a different link.
11. Run **Opening a PR** when the change lives in a repository.

**Reply:** what the document now makes the agent do differently, the invocation choice and why, what you deleted, and which runtimes you confirmed pick it up.
