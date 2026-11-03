# Rex delegates

Read the [Rex skill](../../rex/SKILL.md) through `rex __internal skill` for the installed CLI contract, targets, and IDs. Delegate owns this workflow's invocation, pane placement, and result-file policy. Its [runner selection](../SKILL.md#choose-the-runner) authorizes Rex when `REX_BLOCK` is set, including tasks that do not mention Rex. Follow the procedure below instead of the general skill's focus and layout defaults. When `rex` is missing from `PATH`, call `"$REX_BIN_DIR/rex"`.

Rex has no agent commands. A pane's agent state comes from the TUI's own [program status](https://www.superlogical.com/rex/docs/build/program-status) reports, which Pi, Codex, and Claude Code send as `working`, then `done` when a turn ends.

## Run

1. Choose a task-based agent name matching `[a-z][a-z0-9_-]{0,31}`, such as `t01-readers`. It becomes the pane label. Write the brief to a file as Delegate requires. Every runner takes the same prompt as its final argument:

   ```text
   Read the brief at <path> in full and execute it end to end without stopping for confirmation. When finished, write your completion report as Markdown to <run-dir>/result.md, then reply DONE.
   ```

2. Launch the TUI in a new pane with the [Pi](pi-cli.md#rex-tui), [Codex](codex-cli.md#rex-tui), or [Claude Code](claude-cli.md#rex-tui) command after `--`. Create one delegate column to the right of the main thread, then stack later delegates below the last delegate pane:

   ```bash
   rex split -s "$REX_SESSION" -b "$REX_BLOCK" --split=right --focus=false \
   	--label <name> -c <worktree> --json -- <runner command> "<prompt>"
   rex split -s "$REX_SESSION" -b <last-delegate-block> --split=below --focus=false \
   	--label <name> -c <worktree> --json -- <runner command> "<prompt>"
   ```

   Record `.block_ids[0]` beside its delegate in the plan or progress record. Apart from the initial main thread split, split only panes you created. Always pass `--focus=false`. Close only panes you created.
3. Even the stacked heights. Rex nests each split, so for delegate panes `p1` to `pn` from top to bottom, set the border below each `pk` to `ratio = 1/(n-k+1)`. Check the result with `rex session inspect "$REX_SESSION" --json`.

   ```bash
   rex api call -s "$REX_SESSION" session.resize_pane \
   	'{"direction":"vertical","before_block_id":"<pk>","after_block_id":"<pk+1>","ratio":<1/(n-k+1)>}'
   ```

4. Confirm the model and effort in the TUI header or footer with `rex capture -s "$REX_SESSION" -b <block> --trim`.
5. Run [`scripts/rex-wait.sh`](../scripts/rex-wait.sh) `"$REX_SESSION" <block>` through the calling shell tool's background facility so the main thread receives a completion notification. Collect that same wait. It prints the final status record and exits with:

   | Exit | State | Next |
   | --- | --- | --- |
   | 0 | `done` or `idle` | Read the report. |
   | 2 | `blocked` | Read the pane with `rex capture` and escalate its question to the user. Do not answer approval dialogs yourself. |
   | 3 | `error` | Diagnose under [Failure diagnosis](../SKILL.md#failure-diagnosis). |
   | 4 | pane closed or program exited | Capture what remains and treat the run as failed. |
   | 5 | no status after the startup window | The TUI is stuck before its first turn, usually on a trust or login screen. Capture the pane and escalate. |

6. Read the final report from the file with `cat <run-dir>/result.md`. Pane output is for status, not the completion report. A missing report leaves the assignment incomplete, since a TUI that ends its turn with a question also reports `done`. Once the wait confirms a settled state, run `rex block close -s "$REX_SESSION" <block>` and record the closure under [Writer handoff](../SKILL.md#writer-handoff). Apply [Delegate's acceptance check](../SKILL.md#accept) after closure: read the diff and rerun the brief's verification. Close owned panes after abandoned or restarted runs too.

## Pitfalls

- The command after `--` runs in the login shell's environment, not its interactive configuration, and the prompt travels as one argument. Keep it to the fixed prompt above and put everything else in the brief.
- Stopping a delegate with `rex send-key -s "$REX_SESSION" -b <block> ctrl+c` can leave uncommitted edits or partial cloud actions. Inspect its worktree and command log before relaunching. Pass any leftover draft to the successor as an explicit addendum in its brief.
- Concurrent Codex starts can log `failed to install system skills … Directory not empty`. This error is harmless and needs no action.
