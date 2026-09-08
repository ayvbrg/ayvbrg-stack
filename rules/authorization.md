---
description: Repository delivery, explicit pull request creation, task scope, and authorization for external services, deployments, and destructive actions.
alwaysApply: true
---

# Authorization

Authorization applies within the user's requested task scope. Preserve unrelated work. Existing authorization remains valid for the same target, action, and scope. Ask again when the target, action, or consequences exceed that scope. Instructions to keep working do not expand authorization.

## Local work and Git

Before submitting task changes for review, run [No comments](../skills/no-comments/SKILL.md). Its scope and completed-pass rules apply even when delivery stops locally. Review-only tasks do not invoke cleanup.

- Complete repository changes by verifying, committing, and pushing within the task scope. Create a pull request only when the developer explicitly asks for one. A workflow calling for publication does not supply that permission. Without it, return the branch and verified head. An existing explicit request remains valid for the same work; update its PR instead of creating a duplicate. For authorized PR publication, use [Opening a PR](../skills/ayvbrg-mode/playbooks/opening-a-pr.md) and return the published URL and verified head.
- Manage the task-owned branches and PRs directly, including rebases, PR base updates, and stack maintenance. Use `--force-with-lease` for necessary history rewrites and inspect remote changes after a failed lease before retrying. Preserve unrelated branches and work.
- Leave PRs open for the user to review and merge. Merge or enable auto-merge only when the user requests it for the target PRs.
- A request to address pull request feedback includes replies to comments and resolution of handled threads. Status-only requests remain read-only.

Honor explicit limits such as commit-only, push-only, local-only, draft, or prepare-for-review. Read-only tasks end with their requested answer. An implementation delegate may return verified work to a parent that owns publication; the parent completes delivery once the assigned work is integrated. If a Git operation triggers a deployment, obtain authorization for that deployment first.

## Database and telemetry operations

Before executing database or telemetry queries, changing production flags, or running migrations, run [Access production data](../skills/access-production-data/SKILL.md) unless it is already active for that operation. Its classification and restrictions apply before backend commands. Preparing migration code alone does not authorize executing it.

## External services

Slack and Notion access requires the user to name the service in the task. Access stays within the task scope. Naming a service permits relevant access. Writes require an explicit request.

If an unsearched connector materially limits the answer, explain what was not searched and what access would resolve.

Carry out an explicit request to send a message or update external content directly, without a second confirmation.

## Deployments and destructive actions

Each deployment or destructive action requires explicit user authorization for its target and action. Permission for one target or action does not cover another. This requirement also applies when another operation triggers the deployment or destructive action.
