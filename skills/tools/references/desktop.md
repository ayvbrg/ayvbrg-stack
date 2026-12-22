# Desktop recipe

`desk` drives native apps through the local cua-driver. It works in the background, so the user keeps their cursor and focus. Use the browser tools for a web page, and an app's own CLI or files when they reach the same result.

1. **Capture** the app with `desk capture APP`, or start it with `desk open APP [FILE]`. Add `--new` to `open` when the user or another agent may be using the same app. The header names the window as `window=PID:ID`, each control prints as a row numbered `[N]`, and `image:` names a picture of the window. Open the picture when the rows do not show what you need, as in a canvas or a chart.

   **Complete when:** the header names the window you want, and the rows show the state you expect to start from, since apps reopen with old content even with `--new`. Pick another window with `desk windows APP` and `desk capture -w PID:ID`.

2. **Act** on that window with `-w PID:ID`, by number with `--on N`, or by image pixel with `--at X,Y` when no row covers the spot. Put the actions you already know into one `desk run`, and end it where the next action depends on a result, because `run` prints one diff at the end:

   ```bash
   desk run -w 844:10725 "click --on 14" "type 'Q4 review'" "key cmd+s"
   ```

   Reach menu commands with `desk menu -w PID:ID File "Export As…"`. A wrong name fails with the names that exist. Quit an instance you started with `desk menu -w PID:ID APP "Quit APP"`. `desk --help` lists the actions, and `desk ACTION --help` shows examples.

3. **Read the diff** that each action prints: `+` added, `~` changed, `-` removed. `Sent, effect not verified` leaves the diff as your only evidence. Take the next number from the newest output, and apply any `reindexed: [3-6] -> [9-12]` line to the numbers you kept.

   On `no change`, look again with `desk capture -w PID:ID` before you repeat an action, because the first one may have landed late. If the window still shows no effect, repeat it once with `--foreground`, which brings the window to the front.

**Complete when:** the requested result shows in a fresh capture, or in the file the app wrote.

## Driver guides

The installed driver ships a guide for each case below, matched to its version, in `~/.cua-driver/skills/cua-driver/`. They describe driver tools, which you call as `cua-driver call TOOL '{...}'`.

| Case | Guide |
| --- | --- |
| Page content in a browser the user already has open | `BROWSER.md` |
| A recording of the run | `RECORDING.md` |
| An app that refuses or ignores input, or missing permissions | `MACOS.md`, `WINDOWS.md` or `LINUX.md` |
| Loops and branches in one call (`run_script`), or drags that need tuning | `WORKFLOW.md` |
| The driver will not start | `RUNTIME.md`, after `cua-driver doctor` |
