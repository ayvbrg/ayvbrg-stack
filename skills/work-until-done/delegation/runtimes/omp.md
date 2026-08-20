# OMP runtime

This adapter maps work-until-done onto OMP. `../../SKILL.md` and the files under
`../../playbooks/` and `../../prompts/` own workflow behavior.

Runtime references: [task tool](https://github.com/can1357/oh-my-pi/blob/main/docs/tools/task.md),
[Agent Hub](https://github.com/can1357/oh-my-pi/blob/main/docs/agent-hub.md), and
[agent discovery](https://github.com/can1357/oh-my-pi/blob/main/docs/task-agent-discovery.md).

## Orchestrator

- Keep orchestration in the primary session. Use `task` for delegated work and
  `hub` to steer or continue an existing child.
- Every child starts without the parent conversation and inherits the parent's
  working directory. Include the absolute session worktree path and branch in
  each applicable prompt.
- Omit `isolated`. The session already owns its worktrees and issue branches. OMP
  isolation would create another temporary workspace and return a patch or
  branch outside the session's lifecycle.
- Keep issue claims, provisioning, integration worktrees, finding triage,
  verification, merges, state, and the final report in the primary session.
- OMP may give a child `task` when its agent definition allows spawning and
  recursion depth remains. Tell every child that the primary owns fan-out.

## Roles

Use these OMP agent types:

| Workflow role        | `agent`    | Prompt                    |
| -------------------- | ---------- | ------------------------- |
| Session planner      | `scout`    | `../../prompts/plan.md`      |
| Issue implementer    | omit       | `../../prompts/implement.md` |
| Review fixer         | omit       | `../../prompts/fix.md`       |
| Adversarial reviewer | `reviewer` | `../../prompts/review.md`    |
| PR author            | omit       | `../../prompts/pr.md`        |

Omitting `agent` uses OMP's configured default task agent. Use a stable unique
CamelCase `name` for each child. Start a fresh child for every issue-repo scope,
reviewer, fixer, and PR.

## Task calls

When `task.batch` is enabled, the tool takes `{ context, tasks[] }`. Put shared
session facts in `context`; put the fully substituted role prompt in each
item's `task`. `name` and `agent` belong on each item.

- Use one-item batches for a dependency such as session planning.
- Put independent issue implementers, reviewers, or PR authors in one batch.
- OMP's session semaphore queues work beyond `task.maxConcurrency`. A queued
  child is pending, not failed.
- If the live tool schema has batch mode disabled, use flat task calls. Each
  prompt is already self-contained, so no shared context file is required.

## Results and follow-up

- With `async.enabled=true`, ordinary tasks return agent and job IDs, then
  deliver results into the parent conversation. With async disabled, the tool
  returns settled results inline. Agent definitions can override this by
  declaring blocking execution.
- Record every expected child. Match results by agent name and verify claimed
  commits, candidate SHAs, clean trees, and checks in the primary session.
- Use `hub wait` only when no independent work remains. A bare wait returns on
  the first child completion or incoming message.
- Use `hub send` to steer or continue the same assignment. Start a fresh child
  for a new role or candidate.
- A settled `hub jobs` or `hub wait` snapshot consumes that completion delivery.
  Use those commands for diagnosis, not polling.
- Read `agent://<name>` for full output and `history://<name>` for the transcript
  when the delivered preview is insufficient.
