---
name: make-pr-easy-to-review
description: Prepare a PR for review by cleaning noisy history, sharpening the description, and adding reviewer guidance without changing code behavior. Use for "make this easy to review", "tidy this PR", "clean up commits", or "annotate the diff".
---

# Make PR Easy to Review

Make the PR's intent, important files, and risk quick to grasp, with code behavior unchanged.

1. Resolve the PR from the user's URL or the current branch.
2. Inspect commits, diff size, changed paths, generated files, and the description for reviewability issues: noisy commits, a stale description, unrelated changes, mechanical changes mixed with logic, missing tests, or no clear reviewer entry point. When notes cannot make the PR reviewable, recommend a split instead of polishing around it.
3. Before rewriting history or force-pushing, propose a plan; rewrite history only when the user asks for it or agrees to the plan.
4. Apply the plan, keeping hooks running unless the user explicitly asks to bypass them, then verify the tree or diff still matches the intended code.

Done when the description matches the diff and any rewritten history keeps the intended tree.

## History cleanup

Record the original tree first:

```bash
gh pr view <PR> --json title,headRefName,baseRefName,state,commits
git fetch origin <headRefName> <baseRefName>
ORIGINAL_TREE=$(git rev-parse origin/<headRefName>^{tree})
```

Group commits in dependency order: schema/storage or generated API definitions, core logic, wiring and integration, UI or surface behavior, tests.

After rewriting, verify content identity:

```bash
echo "Original tree: $ORIGINAL_TREE"
echo "Current tree:  $(git rev-parse HEAD^{tree})"
git diff origin/<headRefName> --stat
```

Push only when every tree difference is intended.

## Reviewer guidance

Prefer the description and review notes over code edits:

- A TL;DR that matches the actual diff.
- Core files separated from generated or mechanical ones.
- Risky behavior changes, migration order, rollout plan, and test coverage called out.
- Links to issue trackers, dashboards, or design docs that explain intent.

Name every meaningful behavior change outright; never fold one into "cleanup".
