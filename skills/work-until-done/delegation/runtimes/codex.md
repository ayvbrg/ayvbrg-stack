# Codex runtime

This adapter maps work-until-done onto Codex. `../../SKILL.md` and the files under
`../../playbooks/` and `../../prompts/` own workflow behavior.

## Orchestrator

- Keep orchestration in the primary agent. It owns issue claims, worktree
  provisioning, integration worktrees, finding triage, verification, merges,
  state, and the final report.
- Use `spawn_agent` for each bounded delegated task. Set `fork_turns` to `none`
  because every role prompt is complete after substitution.
- Include the absolute worktree path and branch in every writable task. Codex
  agents share the filesystem and working directory, so the session worktree is
  the isolation boundary.
- Tell every child that other agents are active. A worker owns only its named
  issue worktree or integration task and preserves edits outside that scope.
- Omit the model and reasoning fields on `spawn_agent` so each child inherits
  the session model. Set them only to carry a user-supplied model policy, never
  a hardcoded ID.

## Roles

Use these `agent_type` values:

| Workflow role        | `agent_type` | Prompt                    |
| -------------------- | ------------ | ------------------------- |
| Session planner      | `default`    | `../../prompts/plan.md`      |
| Issue implementer    | `worker`     | `../../prompts/implement.md` |
| Review fixer         | `worker`     | `../../prompts/fix.md`       |
| Adversarial reviewer | `explorer`   | `../../prompts/review.md`    |
| PR author            | `worker`     | `../../prompts/pr.md`        |

Use a short unique lowercase `task_name` with underscores, such as
`implement_gateway_123` or `review_gateway_123_b`. Start a fresh child for every
issue-repo scope, reviewer, fixer, and PR. Reuse a child only to continue the
same unfinished assignment.

## Concurrency

Codex counts the primary agent toward its runtime slot limit. When the runtime
has four slots, the session can run three children at once.

- Spawn independent issue implementers and PR authors up to the smaller of the
  session cap and the available child slots.
- Spawn both adversarial reviewers for a candidate together. Triage only after
  both return.
- A missing slot is capacity pressure, not task failure. Use `wait_agent` only
  when no independent primary-agent work remains, with a timeout long enough
  to avoid polling.

## Results and steering

- Record each child ID and canonical task name in `STATE.md` when dispatching.
- Match completion deliveries to those IDs. Verify every claimed commit,
  candidate SHA, clean tree, and check result from the primary agent before
  advancing the workflow.
- Use `send_message` to correct a running assignment. Use `followup_task` only
  to continue that same assignment after the child becomes idle.
- Use `list_agents` for diagnosis, not routine polling. Use `interrupt_agent`
  only when a child is working against stale or unsafe assumptions.
- Process returned evidence while other children run. Merge a batch only after
  every expected implementation and reviewer has completed.
