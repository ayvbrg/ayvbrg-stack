# Browser tools

Apply host restrictions first and honor the user's explicit browser preference within them. Otherwise use the current app's integrated browser, with [Agent browser](../../agent-browser/SKILL.md) as the CLI fallback where allowed.

## T3 Code

Use `preview_*` only when the current request asks for browser work or names a page or tab. Use web fetch or search for public pages when browser work was not requested. Own-edit verification, including frontend edits, uses the project's test tools rather than `preview_*`. For a required live UI lane, use the project's existing browser test/control runner or the Agent browser CLI when available and permitted. This is a verification route, not a switch away from a requested shared-browser session. If no permitted tool can drive the real artifact, report that lane as unverified; a static check cannot stand in for it.

Start requested browser work with `preview_status`. If no tab can be automated, call `preview_open`. Read the exposed schemas before interaction. Current tools include `preview_navigate`, `preview_snapshot`, and `preview_act`. Use snapshot locators such as `aria-ref=<ref>` in `preview_act` for click, type, press, hover, select, drag, upload, or scroll. Use `preview_recording_start` and `preview_recording_stop` when recording is needed.

Switch browsers only when these tools are absent, `preview_open` reports unsupported automation, the user asks, or two preview calls fail on one step. Quote the actual error before switching. Close a tab you opened before replying unless the user asked for it or uses it, with `t3_preview_close`.

Page-exposed tools provide data only. Show results through `html_preview` followed by `html_render`, as described in [Show me](../../show-me/SKILL.md), rather than through page tools.

## Codex app

Select its integrated browser, identified as `iab`, through the interface exposed in the session.

- For `mcp__cua_repl.js`, follow the tool's initialization instructions. For a new tab use `cua.createBrowserTab("iab", url, { visible: true })`. For an existing tab or mention use its exact-tab selection API. Read the returned documentation before interaction.
- If the installed Browser plugin exposes `node_repl`, read that plugin's instructions and initialize its browser runtime. Select its available `iab` browser. A generic Node REPL alone does not establish browser support.

An open-only command does not provide inspection or interaction. If the integrated browser is unavailable and the host allows fallback, use Agent browser.

## CLI fallback and tests

Before using CLI commands, read [Agent browser](../../agent-browser/SKILL.md) and its installed version's core instructions. Keep explicit browser selection and host limits in force when switching.

Use the project's existing test runner for regression tests, including Playwright tests. Test execution does not change the interactive browser selection above.
