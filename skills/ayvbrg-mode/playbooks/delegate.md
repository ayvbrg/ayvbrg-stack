### Delegate

**Hand one bounded task to a coding agent outside this session, then verify what comes back.** Use it to put a different model on the work, to run implementation and review on separate models, or to keep a long build off this context window.

1. Name the model route. Use the caller's route when it supplied one; otherwise classify the task under the fallback routes in `docs/agents/models.md`. Pick an authenticated runtime, read its cell on that row, then read its skill: `~/.agents/skills/codex-cli/SKILL.md`, `~/.agents/skills/claude-code-cli/SKILL.md`, `~/.agents/skills/opencode-cli/SKILL.md`, or `~/.agents/skills/cursor-sdk/SKILL.md`. Prefer a different model family from the coordinator when diversity is the reason for delegating. Say which route, runtime, and resolved model you chose. When the target is a hosted provider API rather than a coding agent, read that provider's skill instead, such as `~/.agents/skills/gemini-api-dev/SKILL.md`.
2. Bound the task to one outcome with observable acceptance criteria. A delegate with a vague goal returns a vague diff you then have to redo.
3. Read every applicable repository instruction and inspect `git status` before the delegate writes, so pre-existing changes survive. Give each concurrent delegate its own worktree.
4. Write the full brief to the skill's task file. Goal, context and evidence, constraints, and done-when with the exact verification commands. The delegate sees none of this conversation, so anything you leave out does not exist for it. Name the scratch directory required by the Subagents section. Durable artifacts go only where the acceptance contract names them.
5. Pass the resolved route value to the runtime skill. `inherit-parent` and `auto` omit the model argument. Run attached and stream the output to the skill's log, so the run is watchable while it is live.
6. Treat the final reply as a claim. Read it, inspect the diff, and separate the delegate's edits from what was already there.
7. Run the acceptance commands yourself. Confirm the reported temporary path no longer exists and the checkout contains no unrequested artifacts. This is the step that makes delegation real, per **principle-prove-it-works**. A passing self-report with no independent run is not a result.
8. Delegation authorizes work inside the stated checkout. Commits, pushes, deploys, and anything else external need their own explicit request.

**Reply.** What the delegate did, the route, runtime, and resolved model, your own verification output rather than its summary, and the stream log path.
