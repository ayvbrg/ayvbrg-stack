# OpenCode runtime

This adapter maps work-until-done onto OpenCode. `../../SKILL.md` and the files
under `../../playbooks/` and `../../prompts/` own workflow behavior.

Runtime references: [agents](https://opencode.ai/docs/agents/),
[configuration](https://opencode.ai/docs/config/), and
[CLI flags](https://opencode.ai/docs/cli/).

## Orchestrator

- Run the session from the `build` primary agent. The `plan` primary agent is
  permission-restricted and does not provide the writable orchestration
  contract.
- Keep orchestration, integration worktrees, triage, verification, merges,
  state, and final reporting in the primary session.
- OpenCode child sessions get fresh conversation context and share the project
  filesystem. Include the absolute session worktree path, branch, and all task
  evidence in each prompt.
- Keep the default `subagent_depth` of `1`. It lets the primary launch children
  and prevents those children from launching another level.

## Task calls

Use `task` with these fields:

- `subagent_type: general`
- a short `description`
- the fully substituted role prompt in `prompt`
- no `task_id` for a fresh child

Use `general` for every session role. It has the shell and edit access needed by
implementation, probes, verification, and PR publication. The Task call has no
per-invocation worktree-isolation or model field; the configured agent owns its
model and permissions.

Start a fresh child for every issue-repo scope, reviewer, fixer, and PR. Use a
returned `task_id` only to continue the same unfinished assignment.

## Parallelism and completion

- Emit independent Task calls together and respect the session's concurrency cap and
  file ownership. Separate issue worktrees are the write boundary.
- Background Task execution requires
  `OPENCODE_EXPERIMENTAL_BACKGROUND_SUBAGENTS=true`. When the live Task schema
  exposes `background`, set it to `true` for independent work and rely on
  completion notifications. Do not set an unsupported field.
- Without background support, Task calls return their results normally. A
  serial runtime is slower but does not change the dependency or review
  gates.
- Never poll a background task. Continue independent work until OpenCode injects
  its completion result.
- Verify every claimed commit, candidate SHA, clean tree, and check result in
  the primary session. Merge a batch only after every expected implementation
  and reviewer has returned.
