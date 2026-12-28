# desk

`desk` lets an agent, or you, see and control desktop apps from the command line. [cua-driver](https://github.com/trycua/cua) does the clicking, typing, and screenshots.

## Install

`./install.sh` at the repository root installs every tool. To install only this one, run `uv tool install --editable .` here.

`desk` also needs cua-driver on your `PATH`, installed and running:

```bash
curl -fsSL https://cua.ai/driver/install.sh | bash
cua-driver doctor
```

On macOS, grant the driver the Accessibility and Screen Recording permissions. `cua-driver doctor` checks both. In Windows PowerShell, type `desk.exe`, because `desk` opens the Windows display settings.

## Use it

```bash
desk open TextEdit notes.txt --new
desk run -w 844:10725 "click --on 1" "type Hello" "key cmd+s"
desk capture -w 844:10725 --find Save
```

`open` prints the window's name, such as `window=844:10725`, the path of a screenshot, and a numbered list of controls. Pass that name with `-w` to every action. `--on 1` means control 1 in the latest list for that window.

## Commands

| Command | What it does |
| --- | --- |
| `windows [APP]` | Lists windows, frontmost first, as `PID:ID`, app, and title |
| `open APP [FILE...]` | Starts the app in the background, waits up to 15 seconds for a window, and captures it. `--new` starts a separate instance. |
| `capture [APP]` | Saves an image of a window and numbers its controls. The default is the frontmost window. An exact app name wins over a partial match. |
| `click` | Clicks a control with `--on N`, or a pixel of the last image with `--at X,Y` |
| `type TEXT` | Inserts text at the focus, or into a control with `--on N`. `--stdin` reads the text from standard input. |
| `set VALUE --on N` | Replaces the value of a field, slider, or dropdown |
| `key KEYS` | Presses a key or shortcut, such as `return` or `cmd+s` |
| `scroll DIRECTION` | Scrolls 3 notches, or `--amount N` |
| `drag --from X,Y --to X,Y` | Drags between two pixels of the last image |
| `menu ITEM...` | Runs an item of the app menu, such as `menu File "Export As…"` |
| `wait TEXT` | Waits up to 10 seconds for a label to show, or to disappear with `--gone` |
| `run ACTION...` | Runs several actions in order and stops at the first failure. Without arguments it reads one action per line from standard input. |

After an action, `desk` prints what changed in the window. `desk COMMAND --help` lists the options and examples.

- Input goes to the window in the background. If an action has no effect, add `--foreground` to bring the window to the front first.
- `--dry-run` prints the driver calls without sending them.
- `--json` prints the driver's result.
- `desk` prints at most 150 controls and saves the full list to a file. Use `--find TEXT` to filter.
- A failed action exits 1 with the driver's reason. Wrong usage exits 2.

Agents can control different windows at the same time, because every action names its window. `desk` keeps the latest capture of each window in the system's temporary directory.

## Test

Run `uv run pytest` in this directory. The tests do not need the driver.
