---
name: pr-review-canvas
disable-model-invocation: true
description: Render a GitHub PR as an interactive HTML review walkthrough, with core vs mechanical files, reviewer annotations, and diffs with moved-code detection.
---

# PR Review Canvas

Render an interactive HTML review of a GitHub PR that reads like a peer walking you through what matters.

## Steps

### 1. Fetch PR data

Run these in parallel. The last one saves the patches as JSON through `jq`, which escapes them correctly:

```bash
gh api repos/{owner}/{repo}/pulls/{number} --jq '{title, body, user: .user.login, state, additions, deletions, changed_files, base: .base.ref, head: .head.ref}'
gh api repos/{owner}/{repo}/pulls/{number}/files --paginate --jq '.[] | {filename, status, additions, deletions, patch}'
gh api repos/{owner}/{repo}/pulls/{number}/comments --jq '.[] | {user: .user.login, body, path, line}'
gh api repos/{owner}/{repo}/pulls/{number}/files --paginate \
  --jq '[.[] | {key: (.filename | gsub("[^a-zA-Z0-9]"; "_")), value: (.patch // "")}] | from_entries' \
  > /tmp/pr-patches-{number}.json
```

### 2. Write the body HTML

Read the diffs, understand the PR, and write the `<body>` content to `/tmp/pr-review-{number}-body.html`, in whatever structure explains this PR best. A typical shape:

- Header with title, PR number, author, and stats
- Summary box saying what the PR does in plain English
- Core file sections with annotations and diffs, expanded (`.file-body.open`)
- Mechanical and boilerplate files collapsed
- Review checklist at the bottom

Add whatever else makes the review clearer: diagrams (inline SVG, mermaid via CDN, ASCII art in `<pre>`), before/after flowcharts, old-vs-new behaviour tables, callouts for warnings, questions, or gotchas, interactive widgets, and your own inline `<style>` and `<script>` blocks. For verbose code, give a **pseudocode summary** with the real diff collapsed below in a `.bp-section` labelled "Show full implementation": 150 lines of retry, backoff, and error handling is often just "fetch with exponential backoff and circuit breaker."

```html
<div class="file-card">
  <div class="file-hdr" onclick="toggle(this)">
    <span class="fname">retryClient.ts</span>
    <div class="fstats"><span class="pill add">+173</span><span class="pill del">&minus;11</span><span class="chev open">&#9654;</span></div>
  </div>
  <div class="file-body open">
    <div class="file-note">
      <strong>What this does in plain English:</strong>
      <pre style="margin-top:8px;color:var(--text);font-size:12px;line-height:1.6;">
fetch(url):
  if circuit breaker is open → fail fast
  retry up to N times:
    try fetch with timeout
    on success → close circuit breaker, return
    on retryable error → wait (exponential backoff + jitter)
    on non-retryable error → throw
  circuit breaker records failure</pre>
    </div>
    <div class="bp-section" style="margin:0;border:0;border-radius:0;">
      <div class="bp-hdr" onclick="toggleBP(this)">
        <span>Show full implementation (+173 lines)</span><span class="chev">&#9654;</span>
      </div>
      <div class="bp-body"><div data-diff="retryClient"></div></div>
    </div>
  </div>
</div>
```

Place diffs with `<div data-diff="KEY"></div>`, where `KEY` is the file path with every non-alphanumeric character replaced by `_` (`path/to/file.ts` → `path_to_file_ts`), matching the JSON keys from step 1. After DOM load the renderer fills each placeholder from the `<script id="pr-diffs-json" type="application/json">` element in `template.html`.

### 3. Assemble

Patch strings can contain `</script>` as well as newlines, backslashes, and quotes, so even `json.dumps(...)` pasted into a `<script>` can end the tag early. Never embed patches by hand; inject them with this script, run from this skill's directory:

```bash
python3 <<'PY'
import json
from pathlib import Path

patches = json.loads(Path('/tmp/pr-patches-{number}.json').read_text())
html = Path('/tmp/pr-review-{number}-body.html').read_text()
css = Path('styles.css').read_text()
js = Path('renderer.js').read_text()
tmpl = Path('template.html').read_text()

# Prevent literal </script> from terminating HTML script tags early.
safe_json = json.dumps(patches).replace('<', '\\u003c').replace('>', '\\u003e').replace('&', '\\u0026')

out = (
  tmpl.replace('/* INJECT_CSS */', css)
      .replace('/* INJECT_JS */', js)
      .replace('<!-- INJECT_BODY -->', html)
      .replace('{"__PR_DIFFS_PLACEHOLDER__":true}', safe_json)
)

Path('/tmp/pr-review-{number}.html').write_text(out)
PY
```

### 4. Serve

Run this in the background, then open `http://127.0.0.1:8432/pr-review-{number}.html`:

```bash
cd /tmp && python3 -m http.server 8432 --bind 127.0.0.1
```

Use a fixed port: a background shell has no TTY, so Python buffers its "Serving HTTP on..." line and port 0 never reveals its choice. Prefer `cd /tmp` to `--directory`, which varies across Python versions. If 8432 is taken, try 8433, 8434, and so on.

## Toolkit

[styles.css](styles.css) and [renderer.js](renderer.js) are a prebuilt dark theme that the assembly injects into [template.html](template.html) verbatim. Read them before writing the body.

| Class | Purpose |
|-------|---------|
| `.header`, `.header h1`, `.header-meta` | Page header |
| `.pill.add`, `.pill.del`, `.pill.files` | Stat badges (+N, -N, N files) |
| `.content` | Centered content wrapper (max 900px) |
| `.summary` | Summary/TL;DR box |
| `.section-title` | Section heading with bottom border |
| `.ic` | Inline code reference (mono, blue, dark bg) |
| `.file-card`, `.file-hdr`, `.file-body` | Collapsible file card (use `onclick="toggle(this)"` on `.file-hdr`) |
| `.file-note` | Sticky reviewer annotation inside a file card |
| `.bp-section`, `.bp-hdr`, `.bp-body` | Collapsed boilerplate card (use `onclick="toggleBP(this)"`) |
| `.bp-note` | Note inside a boilerplate card |
| `.verdict` | Review checklist box |

| Function | Usage |
|----------|-------|
| `toggle(hdrElement)` | Toggle a `.file-body` open/closed |
| `toggleBP(hdrElement)` | Toggle a `.bp-body` open/closed |
| `renderDiff(target, diffInput)` | Render a unified diff. `target` is a DOM element, ID string, or CSS selector; `diffInput` is a raw patch string or an array of lines. renderer.js loads in `<head>`, so inline `<script>` tags can call it directly. |
| `esc(string)` | HTML-escape a string |

`renderDiff` filters import-only lines, folds whitespace-only changes into context, and tints moved code (3+ consecutive lines deleted in one place and added identically elsewhere) blue/purple instead of red/green, with a different purple for moved-plus-small-edit near-matches.

Theme: `#1a1a1a` background, Inter body, IBM Plex Mono code. Colours: `var(--warning)` orange, `var(--success)` green, `var(--danger)` red, `var(--accent)` blue. File headers stick at `top: 0` and notes at `top: 35px` while scrolling.
