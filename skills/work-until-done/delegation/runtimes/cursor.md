# Cursor runtime

This adapter maps work-until-done onto Cursor. `../../SKILL.md` and the files under
`../../playbooks/` and `../../prompts/` own workflow behavior.

Runtime reference: [subagents](https://cursor.com/docs/subagents.md).

## Orchestrator

- Keep orchestration in the parent agent. It owns issue claims, worktree
  provisioning, integration worktrees, finding triage, verification, merges,
  state, and the final report.
- Use the `Task` tool for delegated work. A fresh child starts without the
  parent conversation and shares the local project filesystem, so the session
  worktree is the isolation boundary. Include the absolute worktree path and
  branch in every prompt. The Task call has no working-directory field.
- Omit `environment`, and keep `subagent_type` at `generalPurpose`. Cloud
  subagents and `best-of-n-runner` each create a worktree and branch outside
  the session's lifecycle.
- A direct child can launch one nested Task. Tell every child that the parent
  owns fan-out and that it must not call `Task`.
- Omit the Task call's model field so each child inherits the session model.
  Set it only to carry a user-supplied model policy. Keep model IDs out of this
  adapter because the live choices change.

## Roles

Use `subagent_type: generalPurpose` for every session role. It has the shell and
edit access needed by implementation, probes, verification, and PR publication.

| Workflow role        | Prompt                    |
| -------------------- | ------------------------- |
| Session planner      | `../../prompts/plan.md`      |
| Issue implementer    | `../../prompts/implement.md` |
| Review fixer         | `../../prompts/fix.md`       |
| Adversarial reviewer | `../../prompts/review.md`    |
| PR author            | `../../prompts/pr.md`        |

Pass the fully substituted role prompt as `prompt` with a short `description`.
Start a fresh Task call for every
issue-repo scope, reviewer, fixer, and PR. Omit `resume` on a fresh child. Use a
returned agent ID as `resume` only to continue that same assignment.

## Foreground and background

- Run a blocking dependency, such as session planning, in the foreground by
  omitting `run_in_background` or setting it to `false`.
- For independent work, emit Task calls together with
  `run_in_background: true`. Record every returned agent ID in `STATE.md`.
  Separate issue worktrees are the write boundary.
- In Multitask Mode, Cursor requires `run_in_background: true` on every Task
  call. Treat that as a background runtime, not a failed dispatch.
- Completion arrives as a Task notification after the parent ends its turn.
  End the turn or continue independent parent work, then match every result
  to the recorded ID, expected role, and candidate SHA.
- Use `resume` with `interrupt: true` only when a running child is working
  against stale or unsafe assumptions. Start a fresh child for a new role or
  candidate.
- Verify every claimed commit, candidate SHA, clean tree, and check result in
  the parent agent before advancing. Merge a batch only after every expected
  implementation and reviewer has returned.
