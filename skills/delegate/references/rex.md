# Rex delegates

When `REX_BLOCK` is set, every delegate runs as a visible TUI in a Rex pane, even when the task does not mention Rex. `rex __internal skill` holds the CLI contract, and `"$REX_BIN_DIR/rex"` works when `rex` is not on `PATH`. Rex has no agent commands. Pi, Codex, and Claude Code report `working`, then `done`, through Rex [program status](https://www.superlogical.com/rex/docs/build/program-status).

1. **Launch.** Pick a name matching `[a-z][a-z0-9_-]{0,31}`. Put the [Pi](pi-cli.md#rex-tui), [Codex](codex-cli.md#rex-tui), or [Claude Code](claude-cli.md#rex-tui) command after `--`, with this fixed prompt as its last argument: `Read the brief at <path> in full and execute it end to end without stopping for confirmation. When finished, write your completion report as Markdown to <run-dir>/result.md, then reply DONE.`

   ```bash
   rex split -s "$REX_SESSION" -b "$REX_BLOCK" --split=right --focus=false \
   	--label <name> -c <worktree> --json -- <runner command> "<prompt>"
   ```

   Stack later delegates with `-b <last-delegate-block> --split=below`. Record `.block_ids[0]`, and split or close only panes you created.
2. **Even the heights.** For delegate panes `p1` to `pn`, top to bottom, set the border below each `pk` to `1/(n-k+1)` with `rex api call -s "$REX_SESSION" session.resize_pane '{"direction":"vertical","before_block_id":"<pk>","after_block_id":"<pk+1>","ratio":<r>}'`.
3. **Confirm** the model and effort with `rex capture -s "$REX_SESSION" -b <block> --trim`.
4. **Wait** with [`scripts/rex-wait.sh`](../scripts/rex-wait.sh) `"$REX_SESSION" <block>` in the background, and collect that same wait.

   | Exit | Meaning | Next |
   | --- | --- | --- |
   | 0 | `done` or `idle` | Read the report. |
   | 2 | `blocked` | Capture the pane and escalate. Never answer an approval yourself. |
   | 3 | `error` | [Failure diagnosis](failures.md). |
   | 4 | Pane or program gone | Capture what remains and treat the run as failed. |
   | 5 | No status after startup | Usually a trust or login screen. Capture and escalate. |

5. **Collect.** Read `<run-dir>/result.md`, because a turn that ends on a question also reports `done`. Close the pane with `rex block close -s "$REX_SESSION" <block>`, including after an abandoned run, then [accept](../SKILL.md#accept) the work.

Keep everything except the fixed prompt in the brief. A delegate stopped with `ctrl+c` can leave partial edits, so inspect its worktree before relaunching.
