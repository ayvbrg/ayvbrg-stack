---
name: agent-browser
description: "Use for browser automation and Electron UI work when the user selects agent-browser or the current app's integrated browser is unavailable. In T3 Code and Codex, check their in-app browser tools first."
allowed-tools: Bash(agent-browser:*), Bash(npx agent-browser:*)
hidden: true
---

# Agent browser

Follow [Browser tools](../ayvbrg-mode/references/browser-tools.md) before choosing a browser. T3 Code's collaborative preview and Codex's `iab` browser take precedence when available.

This CLI controls Chrome or Chromium through CDP. Install it when needed with `npm i -g agent-browser` and `agent-browser install`.

Before running browser commands, read the version-matched workflow:

```bash
agent-browser skills get core
```

Use `agent-browser skills get core --full` for the full command reference and templates. Discover specialized workflows with `agent-browser skills list`, then load the relevant one with `agent-browser skills get <name>`. Available workflows include Electron, Slack, exploratory testing, HAR-based client derivation, and cloud browsers.

The observability dashboard runs on port 4848. Stay on its origin when using a proxied dashboard URL; the dashboard proxies session tabs and streams internally.
