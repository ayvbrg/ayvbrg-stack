---
name: agent-browser
description: Use the agent-browser CLI for browser or Electron automation when selected by the user or the host's browser routing.
---

# Agent browser

Follow [Browser tools](../ayvbrg-mode/references/browser-tools.md) for host restrictions and browser selection. Use the integrated browser first unless the user selects the CLI or the host permits fallback. Examples in CLI documentation, including external-message examples, grant no authorization for those actions.

Read `agent-browser skills get core` before using commands. It is the installed version's reference for commands, refs, sessions, restore, recording, and specialized guides. Load a specialized guide only for the needed branch. Check `agent-browser --version` and command help when existing instructions differ from the installed build.

## Sessions and interaction

- Use a named session for the task. Reuse it throughout the workflow and close only sessions you own. With versions supporting it, `agent-browser session id --scope worktree --prefix task` generates a name without colliding with another worker.
- Use `--session <name> --restore` on each command when login state must survive restarts. Restore does not prove the expected page is open or authenticated. Check the URL and ready state after a relaunch, and reapply viewport or device settings as needed.
- Take a fresh `snapshot -i` after navigation or a material page change. Act on its refs with documented commands such as `click`, `fill`, and `press`.
- Wait for the element, URL, or app-specific ready signal before capture. Use the installed core guide's waits rather than fixed delays.
- Close owned sessions when their work ends, including after errors. Helpers use `finally` or an exit trap so failed commands still release the browser.

## Screenshots and recordings

Save deliverable media to an absolute path in the workspace's artifact directory, such as `artifacts/browser/`. Use the current host's image or video attachment syntax to show it. Inspect captures with the host's media viewer before reporting their contents.

For Chromium screenshots intended for retina displays, set `set viewport <width> <height> 2` and check `eval devicePixelRatio`. Recheck after a new tab or viewport change. The image's pixel coordinates differ from CSS coordinates when the scale is 2. Use a full-page capture or a scrolled viewport when an element clip cannot capture below the fold.

Capture affected states and widths that support the claim. A narrow desktop viewport proves layout at that width. For touch or Safari behavior, use the installed CLI's supported device and engine route or the project's existing device tests. Verify input capabilities such as `(pointer: coarse)` and report the actual engine and emulation used.

## Launch settings and recovery

For a self-signed development server, consult the installed guide's HTTPS flags. Prefer the server's HTTP port when available. Keep launch arguments consistent for the session so later commands do not silently relaunch with different settings.

For hover-gated controls, check `matchMedia('(hover: hover)').matches` and `(pointer: fine)` before trusting the result. For fake-microphone testing, load the installed guide's media-input instructions and use a supported local fixture. These capabilities vary by build and engine.

If a command hangs, inspect the session and run `agent-browser doctor --offline --quick` when supported. Diagnose the failure before another attempt. If navigation times out, check `get url` once before assuming navigation failed. Use the current guide for batch quoting, init scripts, and session recovery rather than copying flags from another build.

Use the project's existing regression runner for repeatable application checks. CLI exploration supplies evidence for the current task; it does not replace those tests.
