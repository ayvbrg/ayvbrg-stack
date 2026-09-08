---
name: make-pr-easy-to-review
description: "Use when preparing implementation work for review or when the user asks to clean up a branch, diff, or pull request, including unpublished work. Keep review-only requests read-only and narrower cleanup requests within their named target."
---

# Make PR easy to review

Prepare a branch, diff, or PR so a reviewer can understand its intent, important files, and risk. Preserve behavior throughout cleanup.

Follow [Repository delivery and authorization](../../rules/authorization.md) for Git operations and external writes. Keep review-only requests read-only and narrow cleanup requests within their named target. Completed repository cleanup follows the authorized delivery operation. Create a PR only when the developer explicitly requested one.

## Workflow

1. Resolve the target from the named PR, branch, ref range, diff, or files. Otherwise use the current branch and its working-tree changes. For a PR, resolve its head and base. For an unpublished branch, use its intended base or the repository's default branch and resolve the merge base. A PR is optional. If the base remains ambiguous, ask before changes that depend on it.
2. Record the target refs, file scope, and working-tree status. Inspect commits, diff size, changed paths, and generated files. Read the PR description only when a PR exists. Preserve unrelated staged, unstaged, and untracked work.
3. Identify reviewability issues: noisy commits, stale description, unrelated changes, mixed mechanical and logic changes, missing tests, or unclear reviewer entry points.
4. For implementation preparation or explicitly requested cleanup, run [no-comments](../no-comments/SKILL.md) with the same target, file scope, and behavior-preserving constraint. Include documentation and configuration changes. Follow its completed-pass reuse rule. Review-only requests skip both no-comments and Comment Sicko. Report findings that require behavior changes instead of applying them.
5. Apply in-scope reviewability improvements. Organize task-owned history under [History cleanup](#history-cleanup). Verify the final diff preserves intended behavior with checks appropriate to the changes. When checking a history-only rewrite, require identical trees.
6. Prepare reviewer guidance for the resulting diff. For a read-only or preparation-only request, return it in the session. Otherwise update the task's PR as needed. When called by another workflow, return the cleanup results to its publication owner. For standalone cleanup, finish through [commit-push](../commit-push/SKILL.md). Publication reuses this completed cleanup pass.

## History cleanup

Reorganize task-owned commits when it improves reviewability, following [Repository delivery](../../rules/authorization.md#local-work-and-git). Preserve unrelated work before any rewrite and use `--force-with-lease` when the remote history needs updating.

In the checkout for the target branch, record the local head and tree after content cleanup and before changing commit history. This works for both published and unpublished branches:

```bash
ORIGINAL_HEAD=$(git rev-parse HEAD)
ORIGINAL_TREE=$(git rev-parse "$ORIGINAL_HEAD^{tree}")
```

Good commit groupings usually follow dependency order:

1. Schema/storage or generated API definitions.
2. Core logic.
3. Wiring and integration.
4. UI or surface behavior.
5. Tests.

After rewriting, verify content identity:

```bash
git diff --exit-code "$ORIGINAL_TREE" 'HEAD^{tree}'
```

Do not push if the tree changed unintentionally.

## Reviewer guidance

Write descriptions and notes with [technical-writing](../technical-writing/SKILL.md) and [unslop](../unslop/SKILL.md). For a PR description, follow the format and attribution in [Opening a PR](../ayvbrg-mode/playbooks/opening-a-pr.md). Reading that formatting reference does not invoke publication.

Cover what the reviewer needs:

- Lead with the problem and result, matching the actual diff.
- Separate core files from generated or mechanical files.
- Call out risky behavior changes, migration order, rollout plan, and test coverage.
- Link issue trackers, dashboards, or design docs when they explain intent.

## Guardrails

- Never hide meaningful behavior changes inside "cleanup".
- Do not bypass hooks unless the user explicitly asks.
- If the change set is too large to make reviewable with notes, recommend splitting instead of polishing around the problem.
