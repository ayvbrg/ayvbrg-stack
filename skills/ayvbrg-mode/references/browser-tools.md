# Browser tools

Honor the user's explicit browser choice. Otherwise select the current app's integrated browser before using an external browser CLI.

## T3 Code

Use the `t3-code` MCP server when its `preview_*` tools are available. Tool names may appear as `mcp__t3_code.preview_status` or `mcp__t3_code__preview_status`.

Start with `preview_status`. If no automation-capable tab is attached, call `preview_open` before deciding that the browser is unavailable. Use `preview_navigate`, `preview_snapshot`, `preview_click`, `preview_type`, `preview_press`, and `preview_wait_for` for interaction. Use `preview_recording_start` and `preview_recording_stop` for video.

A closed preview or a correctable argument error is not a reason to switch browsers. Retry with the documented arguments. Fall back only when the tools are absent or opening the preview reports that automation is unsupported or unavailable.

## Codex app

Select the browser integrated in the Codex app, identified as `iab`. This is not the Chrome extension, an `extension` browser, or a separately launched Chrome window.

- When `mcp__cua_repl.js` or `mcp__cua_repl__js` exposes the CUA runtime with in-app browser support, use `cua.createBrowserTab("iab", url, { visible: true })`. Follow the tool's initialization instructions and returned documentation. For an existing tab mention, use its documented inventory and exact-tab selection flow.
- When the installed Browser plugin uses the `node_repl` MCP server, use `mcp__node_repl.js` or `mcp__node_repl__js`. Load the installed `browser` plugin's instructions, initialize its `scripts/browser-client.mjs` through `setupBrowserRuntime`, and select the `iab` browser with `agent.browsers.get("iab")`. Read its returned documentation before interacting. A tab mention may require selecting the `iab` browser whose `metadata.codexSessionId` matches the mention.

Use only the interface actually exposed by the current session. A generic Node REPL tool alone does not establish browser support. Check for the Browser plugin's runtime and an available `iab` browser. Do not substitute the separate `chrome` plugin or computer control of Chrome for this check. An open-only command such as `open_in_codex` does not provide page inspection or interaction.

## Fallback

When the current app's integrated browser is unavailable, use [Agent browser](../../agent-browser/SKILL.md). Load its version-matched instructions with `agent-browser skills get core` before using its commands.

Use the project's existing test runner for regression tests, including Playwright tests. Test execution does not change the interactive browser selection above.
