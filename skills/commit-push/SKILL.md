---
name: commit-push
description: "Use when the user or a delivery workflow asks to commit changes, push a branch, or publish completed repository work as a GitHub pull request. Honor an explicitly selected commit-only or push-only operation."
---


File PRs through [File PR](../file-pr/SKILL.md) and post comments through [Leaving PR comments](../leaving-pr-comments/SKILL.md). Use `gh`.
# Commit and push

Read the repository instructions before acting. Preserve unrelated work and match the repository's live conventions.

## Route

- Completed repository implementation follows [Opening a PR](../ayvbrg-mode/playbooks/opening-a-pr.md) and uses [Publish a pull request](playbooks/publish.md) for delivery.
- A caller selecting the commit operation uses [Commit](playbooks/commit.md) and stops after the local commit.
- A caller selecting the push operation uses [Push](playbooks/push.md). Commit intended changes first when needed. Completion is the updated remote branch; this route does not create or edit a pull request.

When a caller names the operation, use it. A caller may also supply a subject prefix, reviewed SHA, base, or stricter publication gate; those constraints override the defaults here.

These routes end after the selected operation. When the task also covers monitoring or merging, return the branch or PR and verified head to the calling workflow. For requested PR monitoring, use the [Babysit playbook](../ayvbrg-mode/playbooks/babysit.md).
