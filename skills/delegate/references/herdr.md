# Herdr delegates

When `HERDR_ENV=1`, every delegate runs as a visible TUI in a Herdr pane, even when the task does not mention Herdr. `herdr --skill` holds the CLI contract. This procedure overrides its placement and output defaults.

1. **Place the pane.** Split the first delegate right of the main thread with `herdr pane split --pane "$HERDR_PANE_ID" --direction right --no-focus`, and stack later ones below the last with `--direction down --no-focus`. Even their heights with `herdr pane resize`, and check with `herdr pane layout`. Split, reuse, and close only panes you created. Record each pane ID with its delegate.
2. **Start the agent.** Run `herdr pane run <pane> "cd <worktree> && clear"`. Pick a name matching `[a-z][a-z0-9_-]{0,31}`, such as `t01-readers`, and start the [Pi](pi-cli.md#herdr-tui), [Codex](codex-cli.md#herdr-tui), or [Claude Code](claude-cli.md#herdr-tui) command. Confirm the model and effort with `herdr agent read <name> --source visible`.
3. **Prompt it.**

   ```bash
   herdr agent prompt <name> "Read the brief at <path> in full and execute it end to end without stopping for confirmation. When finished, write your completion report as Markdown to <run-dir>/result.md, then reply DONE." --wait --timeout 60000
   ```

4. **Wait** with `herdr agent wait <name>` in the background, and collect that same wait. On `blocked`, read the pane and escalate its question to the user. Never answer an approval dialog yourself.
5. **Collect.** Read `<run-dir>/result.md`, because pane text is only status. A missing report leaves the assignment incomplete. Close the pane with `herdr pane close <id>` once the agent settles, including after an abandoned run, then [accept](../SKILL.md#accept) the work.

Keep `herdr pane run` commands short, because long ones can lose Enter or quoting. Put a complex command in a script. A stopped delegate can leave partial edits, so inspect its worktree before relaunching. Codex's `failed to install system skills … Directory not empty` on concurrent starts is harmless.
