# Pi runtime

This adapter maps work-until-done onto Pi with the
[`@tintinweb/pi-subagents`](https://github.com/tintinweb/pi-subagents) extension.
`../../SKILL.md` and the files under `../../playbooks/` and `../../prompts/` own workflow
behavior. Stop if the `Agent` tool is unavailable.

## Orchestrator

- Keep orchestration in the primary session. Use `Agent` for delegated work.
- A fresh agent gets a separate conversation and starts in the parent's working
  directory. Include the absolute session worktree path and branch in every
  applicable prompt.
- Omit `isolation: "worktree"`. It creates a Pi-owned `pi-agent-*` branch
  outside the session's worktree lifecycle. Omit `isolated` because it removes
  extension tools and skills.
- Keep integration worktrees, triage, verification, merges, state, and the
  final report in the primary session.
- Nested delegation is opt-in through a custom agent's `allowed_subagents`.
  This skill uses the bundled agents and keeps all fan-out in the primary session.

## Roles

Use these `subagent_type` values:

| Workflow role        | `subagent_type`   | Prompt                    |
| -------------------- | ----------------- | ------------------------- |
| Session planner      | `Plan`            | `../../prompts/plan.md`      |
| Issue implementer    | `general-purpose` | `../../prompts/implement.md` |
| Review fixer         | `general-purpose` | `../../prompts/fix.md`       |
| Adversarial reviewer | `general-purpose` | `../../prompts/review.md`    |
| PR author            | `general-purpose` | `../../prompts/pr.md`        |

Pass the fully substituted role prompt as `prompt` and give each call a short
`description`. `inherit_context` defaults to `false`, so each prompt must carry
all issue links, findings, SHAs, worktree paths, and verification evidence.

Omit `resume` for a fresh child. Use the returned ID as `resume` only to
continue that same assignment. Start one fresh child per issue-repo scope,
reviewer, fixer, and PR. Agent frontmatter overrides call-site values for
`model`, `thinking`, `max_turns`, context inheritance, background mode, and
isolation.

## Foreground and background

- Use a foreground Agent call for work that blocks everything else, such as
  session planning.
- For independent work, emit multiple Agent calls together with
  `run_in_background: true`. Record every returned agent ID.
- The extension defaults to four concurrent background agents, but project
  settings may change `maxConcurrent`. Respect the smaller of that value and
  the session cap. Queued agents are pending, not failed.
- Completion arrives as a `subagent-notification`. Match every result by ID and
  wait for the full expected group.
- Use `steer_subagent` only to redirect a running assignment. Use
  `get_subagent_result` to recover truncated output or wait once when a known
  child blocks progress. Fetching a settled result suppresses its duplicate
  notification.
- Verify every claimed commit, candidate SHA, clean tree, and check result in
  the primary session before advancing the workflow.
