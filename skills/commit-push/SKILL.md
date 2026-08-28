---
name: commit-push
description: Commit intended Git changes or publish a branch by pushing and creating or updating its GitHub pull request. Use for commit, push, publish, or open/update PR requests. A commit-only request stays local.
---

# Commit and push

Read the repository instructions before acting. Preserve unrelated work and
match the repository's live conventions.

## Route

- A commit request uses [playbooks/commit.md](playbooks/commit.md) and stops
  after the local commit.
- A push, publish, or pull request request uses
  [playbooks/publish.md](playbooks/publish.md). Commit intended changes first
  when needed.

When a caller names the operation, use it. A caller may also supply a subject
prefix, reviewed SHA, base, or stricter publication gate; those constraints
override the defaults here.

Remote publication requires the user's push, publish, or pull request intent.
Merging requires a separate explicit request. When the user also asked to
monitor the published pull request, hand its final GitHub URL to the
[Babysit playbook](../ayvbrg-mode/playbooks/babysit.md).
