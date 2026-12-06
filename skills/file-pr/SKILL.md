---
name: file-pr
description: Write and open a pull request, or rewrite an existing PR's title and description. Use when opening a PR.
---

# File PR

1. **Check.** Reuse the branch's open PR if one exists. Diff against the base (usually `origin/main`) and confirm it matches the goal.
2. **Write** the title and body below with [technical-writing](../technical-writing/SKILL.md), then [unslop](../unslop/SKILL.md). Scan both, and any attachment, for secrets and private details.
3. **Open** the PR ready for review with `draft: false`, through the host's PR tool or `gh pr create`. When the GraphQL rate limit is spent, use `gh api repos/<owner>/<repo>/pulls -f title=... -f head=... -f base=... -F body=@<file>`. A stack child targets its parent branch (`--base <parent-branch>`); the root targets trunk.
4. **Link.** In T3, the next tool call is `link_pull_request` with the full URL, once per stack layer. Read the PR back before reporting its state.

The work is done when every PR is open, ready, linked, and its body matches the pushed diff. Continue with the `ayvbrg-mode` Babysit playbook only when the user asked for a babysit. Post PR comments only through [leaving-pr-comments](../leaving-pr-comments/SKILL.md), and only when they serve the request.

## Title and body

Title: `type(scope): subject`, naming a real symbol when one carries the change. Body: a one-minute briefing under 40 lines with these `##` headings in order, dropping empty ones: `## Why`, `## What changed`, `## Scope`, `## Tradeoffs` (only rejected alternatives a reviewer would otherwise ask about), `## Blast Radius`, `## Verification`.

When the repository has its own title convention in recent merged PRs, follow it instead. When it has a PR template, fill the template and fit these sections under it.

Four sections carry more, after Matt Pocock's [`pr`](https://github.com/mattpocock/skills/blob/bbadaa631c37af594e5a05c9cefacd9956136b18/skills/engineering/pr/SKILL.md):

- `## What changed`: lead with the smallest visual that shows the change's shape, usually one, picked from [show-me](../show-me/SKILL.md)'s views: pseudocode, call tree, component tree, file tree, Mermaid, or a shaped diff.
- `## Scope`: report the net lines of code that `net-loc` measures from the diff against the base. It leaves out tests, comments, docstrings, notebooks, and docs. Report the number without gating on it. `install.sh` installs `net-loc`. Without it, run `uvx --from 'git+https://github.com/ayvbrg/ayvbrg-stack#subdirectory=tools/ayvbrg-tools' net-loc`.
- `## Blast Radius`: state the door first. **Two-way** when a revert undoes it; **one-way** when it deletes, migrates, or ships outward, such as sent email, a removed public API, or data written in a new format. Then name what could break.
- `## Verification`: show before and after. Use a screenshot for a visual change; otherwise the exact test that failed and now passes, or the console output that changed. A green suite alone is a claim; pair it with the before. State how you proved the change (repro command output, temporary test run before cleanup, scenario run, or before/after captures). When no permanent test cleared the repo's bar, write `Tests kept: none` and show the proof instead.

> ❌ perf(server): negotiate permessage-deflate on the websocket
>
> ✅ perf(server): cut websocket frame size by 70%+ with gzipping

Open `## Why` with the user's problem:

> ❌ Removed implicit workspace carry-over from every "new thread" entry point (cmd+n / cmd+shift+o, sidebar v1/v2 buttons, command palette). Deleted buildContextualThreadOptions and the v1 sidebar's seed-context machinery.
>
> ✅ My "new worktree" default was ignored when starting new threads on existing worktrees. Super unintuitive. Now your preferences always apply.

Cite links and revisions the reader can open, and explain a local decision in words when its source is private. Attach screenshots or video when they prove a claim; link longer evidence. Mark a bounded status, risk, or required action with a GitHub alert as [leaving-pr-comments](../leaving-pr-comments/SKILL.md) defines.

End the description with the model name and harness that made the changes, for example `Created with <model> in <harness>.` Include subagent models that wrote part of the change. Use the human-readable model name reported by the harness, runtime info, or model catalog rather than a raw slug. Treat models reported by the harness as public by default; do not omit or replace a known model name because it is newer than your training cutoff or unfamiliar. Use the harness name alone only when the harness does not expose a model identity, and never substitute another model's name.
