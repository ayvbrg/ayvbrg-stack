---
name: control-ui
description: Drive and inspect a web, IDE, or Electron UI through a local browser/CDP harness. Use for local UI verification, screenshots, accessibility snapshots, perf profiles, visual diffs, or reproducing UI bugs.
---

# Control UI

Verify UI behavior in a real local browser and capture the evidence: screenshots, snapshots, console and network logs, profiles.

## Setup

1. Start the app with the repo's documented dev command.
2. Reuse the repo's harness when one exists (Playwright tests, Cypress specs, Storybook, browser scripts, Electron launch scripts, snapshot tools) and its installed browser tooling. Otherwise build a temporary probe below, and add Playwright as a project dependency only if the user asks.
3. Connect to the local URL for a web app; for Electron/Chromium, enable a remote debugging port when supported and connect over CDP.
4. Select the page by a positive marker for the surface under test, such as an app root selector, plus a negative marker when needed to avoid the wrong surface. If no page matches, list page titles and URLs instead of guessing.

Discover selectors, ports, and markers from the current repo. Keep test data local and disposable.

## Interaction loop

1. Capture a snapshot or screenshot.
2. Choose a target from that latest page structure, preferring accessibility roles, labels, and stable `data-*` selectors. Click by coordinates only from a screenshot taken immediately before.
3. Perform exactly one structural action: click, type, keypress, drag, scroll, navigate, or resize.
4. Capture a fresh snapshot or screenshot and verify the expected state change. Re-query elements after navigation or structural changes.
5. Save before/after artifacts when the user asked for proof. In a privacy-sensitive workspace, store screenshots or heap snapshots only with the user's explicit agreement.

**Complete when:** each action's expected state change is verified on a fresh capture, and dev servers, debug sessions, and temp profiles you started are cleaned up.

## Web probe

When the repo already has Playwright:

```javascript
import { chromium } from "playwright";

const browser = await chromium.launch();
const page = await browser.newPage({ viewport: { width: 1280, height: 800 } });
await page.goto("http://127.0.0.1:<port>");
await page.getByRole("button", { name: /submit/i }).click();
await page.screenshot({ path: "/tmp/ui-harness-after.png", fullPage: true });
await browser.close();
```

## CDP probe

For Electron or a Chromium app launched with `--remote-debugging-port=<port>`:

```javascript
import { chromium } from "playwright";

const browser = await chromium.connectOverCDP("http://127.0.0.1:<debug-port>");
const pages = browser.contexts().flatMap((context) => context.pages());
let page;
for (const candidate of pages) {
  if (await candidate.locator("<app-root-selector>").count()) {
    page = candidate;
    break;
  }
}

if (!page) {
  console.log(await Promise.all(pages.map(async (p) => ({
    title: await p.title(),
    url: p.url(),
  }))));
  throw new Error("No matching app page found");
}

await page.screenshot({ path: "/tmp/ui-harness-cdp.png", fullPage: true });
await browser.close();
```

Replace `<app-root-selector>` with a stable marker from the current repo, such as a root app node, landmark, or product-specific `data-*` attribute.

## Raw CDP

Use raw CDP only when higher-level browser APIs fall short:

- Performance: CPU profiles, traces, paint flashing, FPS meter, layout shift inspection.
- Memory: heap snapshots and forced GC for leak investigations.
- Network: request blocking, throttling, cache disablement, request/response logs.
- Rendering: viewport changes, color scheme emulation, reduced motion, accessibility checks.
- Debugging: console streaming, exception capture, DOM snapshots.
