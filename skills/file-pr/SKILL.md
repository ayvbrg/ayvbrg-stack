---
name: file-pr
description: Pull request filing. Use when opening a PR, or rewriting an existing PR's title and description.
---

# File PR

1. **Check.** Reuse the branch's open PR if one exists. Diff against the base (usually `origin/main`) and confirm it matches the goal.
2. **Write** the title and body below with [technical-writing](../technical-writing/SKILL.md), then [unslop](../unslop/SKILL.md). Scan both, and any attachment, for secrets and private details.
3. **Open** the PR ready for review with `draft: false`, through the host's PR tool or `gh pr create`. When the GraphQL rate limit is spent, use `gh api repos/<owner>/<repo>/pulls -f title=... -f head=... -f base=... -F body=@<file>`. A stack child targets its parent branch (`--base <parent-branch>`); the root targets trunk.
4. **Link.** In T3, the next tool call is `link_pull_request` with the full URL, once per stack layer. Read the PR back before reporting its state.

The work is done when every PR is open, ready, linked, and its body matches the pushed diff. Continue with the `ayvbrg-mode` Babysit playbook only when the user asked for a babysit. Post PR comments only through [leaving-pr-comments](../leaving-pr-comments/SKILL.md), and only when they serve the request.

## Title and body

Title: `type(scope): subject`, naming a real symbol when one carries the change, unless recent merged PRs show the repository's own convention.

> ❌ perf(server): negotiate permessage-deflate on the websocket
>
> ✅ perf(server): cut websocket frame size by 70%+ with gzipping

Body: a one-minute briefing under 40 lines with these `##` headings in order, dropping empty ones: `## Why`, `## What changed`, `## Scope`, `## Tradeoffs` (only rejected alternatives a reviewer would otherwise ask about), `## Blast Radius`, `## Verification`. When the repository has a PR template, fill it and fit these sections under it.

Four sections carry more, after Matt Pocock's [`pr`](https://github.com/mattpocock/skills/blob/bbadaa631c37af594e5a05c9cefacd9956136b18/skills/engineering/pr/SKILL.md):

- `## What changed`: lead with the smallest visual that shows the change's shape, usually one, picked from [show-me](../show-me/SKILL.md)'s views: pseudocode, call tree, component tree, file tree, Mermaid, or a shaped diff.
- `## Scope`: report, without gating on it, the net lines of code `net-loc` measures from the diff against the base (excluding tests, comments, docstrings, notebooks, and docs). `install.sh` installs `net-loc`; without it, run `uvx --from 'git+https://github.com/ayvbrg/ayvbrg-stack#subdirectory=tools/ayvbrg-tools' net-loc`.
- `## Blast Radius`: state the door first. **Two-way** when a revert undoes it; **one-way** when it deletes, migrates, or ships outward, such as sent email, a removed public API, or data written in a new format. Then name what could break.
- `## Verification`: show before and after. Use a screenshot for a visual change; otherwise the exact test that failed and now passes, or the console output that changed. A green suite alone is a claim; pair it with the before. Name the proof method (repro command output, temporary test run before cleanup, scenario run, or before/after captures); when no permanent test cleared the repo's bar, write `Tests kept: none` beside that proof.

Open `## Why` with the user's problem:

> ❌ Removed implicit workspace carry-over from every "new thread" entry point (cmd+n / cmd+shift+o, sidebar v1/v2 buttons, command palette). Deleted buildContextualThreadOptions and the v1 sidebar's seed-context machinery.
>
> ✅ My "new worktree" default was ignored when starting new threads on existing worktrees. Super unintuitive. Now your preferences always apply.

Cite links and revisions the reader can open, and explain a local decision in words when its source is private. Attach screenshots or video when they prove a claim; link longer evidence. Mark a bounded status, risk, or required action with a GitHub alert as [leaving-pr-comments](../leaving-pr-comments/SKILL.md) defines.

End the description with `Created with <model> in <harness>.`, naming every model that wrote part of the change, subagents included, by the human-readable name the harness, runtime info, or model catalog reports rather than a raw slug. Harness-reported models are public: keep a known name even when it is newer than your training cutoff or unfamiliar. Use the harness name alone only when the harness exposes no model identity, and never substitute another model's name.
