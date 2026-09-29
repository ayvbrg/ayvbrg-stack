# Herdr delegates

Read the [Herdr CLI skill](https://github.com/herdrdev/herdr/blob/v0.9.1/skills/herdr/SKILL.md) through `herdr --skill` for the installed CLI contract, IDs, and agent states. This procedure adds Delegate's placement and acceptance rules. Use it only when `HERDR_ENV=1`.

## Run

1. Create one delegate column to the right of the coordinator with `herdr pane split --pane "$HERDR_PANE_ID" --direction right --no-focus`. Stack later delegates below the last delegate pane with `herdr pane split --pane <last> --direction down --no-focus`. After adding panes, even their heights with `herdr pane resize --pane <top> --direction up --amount <f>`, where `f` is a split-ratio delta. Check the result with `herdr pane layout`. Apart from the initial coordinator split, split only panes you created. Always use `--no-focus`. Reuse and close only panes you created.
2. Record each returned pane ID beside its delegate in the coordinator or progress record. Before starting the agent, run the short command `herdr pane run <pane> "cd <worktree> && clear"`, quoting the worktree path for the pane's shell when needed.
3. Choose a task-based agent name matching `[a-z][a-z0-9_-]{0,31}`, such as `t01-readers`. Start the TUI with the resolved model and effort using the [Codex](codex-cli.md#herdr-tui) or [Claude Code](claude-cli.md#herdr-tui) command. Confirm the model and effort in the TUI header with `herdr agent read <name> --source visible` before handing over work.
4. Write the brief to a file as Delegate requires, then send the prompt below. Both runners use the same prompt, wait, and result-file procedure.

```bash
herdr agent prompt <name> "Read the brief at <path> in full and execute it end to end without stopping for confirmation. When finished, write your completion report as Markdown to <run-dir>/result.md, then reply DONE." --wait --timeout 60000
```

5. Run `herdr agent wait <name>` with its default settled states through the calling shell tool's background facility so the coordinator receives completion notification. Collect that same wait. If the agent reports `blocked`, inspect `herdr agent read <name>` and escalate its question to the user. Do not answer approval dialogs yourself.
6. Read the final report from the file with `cat <run-dir>/result.md`. Pane output is for status, not the completion report. A missing report leaves the assignment incomplete. Apply [Delegate's acceptance check](../SKILL.md#accept): read the diff and rerun the brief's verification. Then run `herdr pane close <id>` and record the closure. Close owned panes after abandoned or restarted runs too.

## Pitfalls

- Long `herdr pane run` commands can fail silently. A fresh shell may lose Enter while initializing, or quoting may leave a `∙` continuation prompt. Keep setup short. For a complex raw command, write a script file and run `zsh <script>`.
- Stopping a delegate can leave uncommitted edits or partial cloud actions. Inspect its worktree and command log before relaunching. Pass any leftover draft to the successor as an explicit addendum in its brief.
- Concurrent Codex starts can log `failed to install system skills … Directory not empty`. This error is harmless and needs no action.
