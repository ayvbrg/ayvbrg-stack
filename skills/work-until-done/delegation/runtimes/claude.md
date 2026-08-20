# Claude Code runtime

This adapter maps work-until-done onto Claude Code. `../../SKILL.md` and the files
under `../../playbooks/` and `../../prompts/` own workflow behavior.

Runtime references: [subagents](https://docs.anthropic.com/en/docs/claude-code/sub-agents)
and [worktrees](https://docs.anthropic.com/en/docs/claude-code/worktrees).

## Orchestrator

- Keep orchestration in the main conversation. It owns issue claims,
  provisioning, integration worktrees, finding triage, verification, merges,
  state, and final reporting.
- Use the `Agent` tool for delegated work. `Task` is a legacy alias.
- Use ordinary subagents, not agent teams. Omit the Agent call's `name` field so
  an interactive session with agent teams enabled does not promote the child
  into a teammate that shares the main working directory.
- Omit `isolation: "worktree"`. Claude-managed worktrees branch from their own
  configured base and sit outside the session's lifecycle.
- Claude subagents start in the main conversation's current directory. Include
  the absolute session worktree path and branch in each prompt. Use absolute file
  paths, and start every Bash command with `cd <worktree> &&` because a child's
  directory change does not persist between tool calls.
- Claude subagents can delegate recursively. Tell every child that the main
  conversation owns fan-out and that it must not call `Agent`.

## Roles

Use these `subagent_type` values:

| Workflow role        | `subagent_type`   | Prompt                    |
| -------------------- | ----------------- | ------------------------- |
| Session planner      | `Plan`            | `../../prompts/plan.md`      |
| Issue implementer    | `general-purpose` | `../../prompts/implement.md` |
| Review fixer         | `general-purpose` | `../../prompts/fix.md`       |
| Adversarial reviewer | `general-purpose` | `../../prompts/review.md`    |
| PR author            | `general-purpose` | `../../prompts/pr.md`        |

Pass the fully substituted role prompt as `prompt` with a short `description`.
Start a fresh Agent call for every issue-repo scope, reviewer, fixer, and PR.
Resume or follow up only to continue the same unfinished assignment.
Omit the Agent call's `model` field so each child inherits the session model.
Set it only to carry a user-supplied model policy, never a hardcoded ID.

## Foreground and background

- Run a single blocking dependency in the foreground when the session permits
  it. In interactive fork mode, Claude Code may run every subagent in the
  background regardless.
- For independent work, emit Agent calls together with
  `run_in_background: true`. Claude Code returns task IDs and later injects
  completion notifications.
- `CLAUDE_CODE_DISABLE_BACKGROUND_TASKS=1` forces foreground execution. Treat
  that as a serial runtime, not a failed dispatch.
- Background subagents keep the tools the session needs, including Bash, Edit, Write,
  Skill, and MCP tools, but Claude Code removes some main-thread tools.
  Permission prompts appear in the main conversation.
- Rely on completion notifications instead of polling. Match every result to
  the expected role and candidate SHA.
- Verify every claimed commit, clean tree, and check result in the main
  conversation before advancing. Merge a batch only after every expected
  implementation and reviewer has returned.
