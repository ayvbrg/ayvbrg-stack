# Work-until-done task rules

Read this file once, then follow the task prompt.

## Boundaries

- Use only the paths the prompt names. When it names a worktree, that worktree
  is your sole write boundary. Start each command for that worktree with
  `cd <worktree> &&`.
- Complete every step in the task yourself. Keep the branch local. Write to
  trackers, labels, comments, merges, or remotes when the prompt assigns that
  write.
- Provisioned `.env` files are read-only symlinks into the clone. Their
  contents stay out of output, logs, and commits.
- Read the spec, tickets, and notes only from the paths the prompt names.
- Preserve tests. A deleted test, a new skip, or a weakened assertion is a
  confirmed defect.

## Scratch artifacts

- Put disposable logs, patches, notes, generated probes, and helper files in
  `{{SCRATCH}}`, which the orchestrator created outside every worktree.
- Keep an artifact in the worktree only when the task or repository requires
  it as part of the result.
- Remove `{{SCRATCH}}` before the final response. Leave the worktree with only
  the intended result. Report `Scratch removed: {{SCRATCH}}` immediately before
  the prompt's required final status line, or as the final line when it has no
  status line.

## Commits

Run the **commit-push** skill and run its commit operation with one override. The subject
is `RALPH: <type>(<scope>): <summary>` within 72 characters. The body uses the
`Summary:`, `Rationale:`, and `Tests:` sections only, with no prose paragraphs
and no `Co-authored-by` trailer.
Preserve every commit that predates your task.

## Read-only review

When the prompt supplies `{{BASE}}`, `{{CANDIDATE}}`, and `{{DIFF_PATH}}`:

- Keep every worktree read-only. The commit rules do not apply.
- Confirm the worktree is clean and HEAD equals `{{CANDIDATE}}`.
- Inspect the log and three-dot diff from `{{BASE}}` to `{{CANDIDATE}}`.
- Read `{{DIFF_PATH}}` when present; compute the diff when it is `none`.

## Context

Every byte a command prints stays in your context for the rest of the run.

- Read focused ranges with `sed -n 'a,bp' <file>` or
  `rg -n -C3 <pattern> <path>`.
- `git diff --stat` first, then `git diff -- <file>` for the files you need.
- Run tests, linters, and probes synchronously with output redirected to a
  file, then `tail` or `rg` that file.
- When the repository configures pre-commit, run it on changed files
  (`pre-commit run --files ...`) and run `--all-files` once before the final
  commit.
- Read each input once and keep notes.
