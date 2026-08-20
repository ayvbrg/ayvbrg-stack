### Delegate

**Hand one bounded task to a coding agent outside this session, then verify what comes back.** Use it to put a different model on the work, to run implementation and review on separate models, or to keep a long build off this context window.

1. Read `~/.agents/DELEGATION.md` in full. It owns the handoff shape, the run record, and the acceptance contract, and every step below assumes it.
2. Pick the runtime and read its skill. `~/.agents/skills/codex-cli/SKILL.md`, `~/.agents/skills/claude-code-cli/SKILL.md`, or `~/.agents/skills/cursor-sdk/SKILL.md`. Choose by what the task needs rather than by habit, and say which you chose and why.
3. Bound the task to one outcome with observable acceptance criteria. A delegate with a vague goal returns a vague diff you then have to redo.
4. Read every applicable repository instruction and inspect `git status` before the delegate writes, so pre-existing changes survive. Give each concurrent delegate its own worktree.
5. Write the full task to `task.md` in the delegation shape. Goal, context and evidence, constraints, and done-when with the exact verification commands. The delegate sees none of this conversation, so anything you leave out does not exist for it. Point it at the absolute path of the global `AGENTS.md` rather than copying its contents, which would drift.
6. Create the run record before launching, and stream the output so the run is watchable while it is live.
7. Treat the final reply as a claim. Read `result.md`, inspect the diff, and separate the delegate's edits from what was already there.
8. Run the acceptance commands yourself from `verify.sh` and append the output to the record. This is the step that makes delegation real, per **principle-prove-it-works**. A passing self-report with no independent run is not a result.
9. Report the native usage fields the provider returned. Never estimate a missing one.
10. Delegation authorizes work inside the stated checkout. Commits, pushes, deploys, and anything else external need their own explicit request.

**Reply:** what the delegate did, which runtime and why, your own verification output rather than its summary, the native usage figures, and the run record path.
