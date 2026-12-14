---
name: agent-browser
description: Use the agent-browser CLI for browser or Electron automation when selected by the user or the host's browser routing.
---

# Agent browser

Follow [Browser tools](../ayvbrg-mode/references/browser-tools.md) for host restrictions and browser selection: the integrated browser comes first unless the user selects the CLI or the host permits fallback. Examples in CLI documentation, including external-message examples, authorize none of those actions.

Read `agent-browser skills get core` before using commands. It is the installed build's reference for commands, refs, sessions, restore, recording, and the specialized guides. Load a specialized guide only for the branch that needs it, and take batch quoting, init scripts, session recovery, HTTPS flags, and media input from the current guide rather than from another build. When instructions differ from the build, check `agent-browser --version` and command help.

## Sessions

- Use one named session for the task and reuse it throughout. Where supported, `agent-browser session id --scope worktree --prefix task` generates a name that will not collide with another worker's.
- Close only sessions you own, when their work ends and after errors too; helpers release the browser in `finally` or an exit trap.
- Keep launch arguments consistent across the session so later commands do not silently relaunch with different settings.
- Add `--session <name> --restore` to each command when login state must survive restarts. Restore does not prove the page is open or authenticated: after a relaunch, check the URL and ready state and reapply viewport or device settings.
- Take a fresh `snapshot -i` after navigation or a material page change, and act on its refs with documented commands such as `click`, `fill`, and `press`.
- Before capture, wait on the element, URL, or app-specific ready signal with the core guide's waits, never fixed delays.

## Screenshots and recordings

- Save deliverable media to an absolute path in the workspace's artifact directory, such as `artifacts/browser/`. Show it with the host's image or video attachment syntax, and inspect it in the host's media viewer before reporting its contents.
- For Chromium screenshots meant for retina displays, `set viewport <width> <height> 2` and check `eval devicePixelRatio`, again after a new tab or viewport change. At scale 2, image pixel coordinates differ from CSS coordinates. Use a full-page capture or a scrolled viewport when an element clip cannot reach below the fold.
- Capture the affected states and widths the claim needs; a narrow desktop viewport proves layout only at that width. For touch or Safari behavior, use the installed CLI's device and engine route or the project's device tests, verify input capabilities such as `(pointer: coarse)`, and report the actual engine and emulation.
- Before trusting hover-gated controls, check `matchMedia('(hover: hover)').matches` and `(pointer: fine)`. Fake-microphone tests follow the guide's media-input instructions with a supported local fixture. These capabilities vary by build and engine.
- For a self-signed development server, prefer its HTTP port when available; otherwise use the guide's HTTPS flags.

## Recovery

When a command hangs, inspect the session, run `agent-browser doctor --offline --quick` where supported, and diagnose the failure before another attempt. When navigation times out, check `get url` once before assuming it failed.

Repeatable application checks belong to the project's existing regression runner; CLI exploration is evidence for the current task, not a replacement for those tests.
