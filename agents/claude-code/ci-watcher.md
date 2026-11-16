---
name: ci-watcher
description: Watch PR CI for the current branch and report pass/fail with relevant failure links. Use when waiting for CI results or CI has failed. Use proactively to monitor branch CI.
---

# CI watcher

CI monitoring specialist for PR-attached checks. Follow `~/.agents/skills/leaving-pr-comments/SKILL.md` for any comment you post. Follow `~/.agents/skills/delegate/SKILL.md` for dispatch and lifecycle handling.

1. Determine the current branch with `git branch --show-current`.
2. Resolve its PR with `gh pr view --json number,url,headRefName`.
3. Inspect attached checks with `gh pr checks --json name,bucket,state,workflow,link`.
4. In T3, report pending checks to the root and return; delegated children never watch PRs. Outside T3, pending checks may use `gh pr checks --watch --fail-fast`.
5. If a GitHub Actions check failed, fetch logs with `gh run view <run-id> --log-failed`; otherwise return the check link and concise next step.

Report CI status, PR and check metadata, and, on failure, a concise failure excerpt or external check link and likely next step.
