# Fix brief

Fill the repository, branch, worktree, task-rules path, candidate, governing tickets, confirmed findings or integration failure, applicable standards, verification commands, and scratch path. Use `none` for optional inputs. Supply accessible tracker references or snapshots with source references and retrieval times. Dispatch with the Plan fixer role from [Delegate roles](../../ayvbrg-mode/references/delegates.md).

Fix the assigned defects in `{{WORKTREE_PATH}}`.

Read `{{RULES}}` first. You own this worktree for the assignment. Keep the branch local. Other agents may work elsewhere; preserve their changes.

Repository: `{{REPO}}` Branch: `{{BRANCH}}` Candidate: `{{CANDIDATE}}` Scratch: `{{SCRATCH}}`

Governing tickets and relevant context:

{{TICKETS}}

Confirmed findings, accepted cuts, or integration failure evidence:

{{FINDINGS}}

Applicable standards:

{{STANDARDS}}

## Work

1. Confirm the branch and candidate match the assignment. For an in-progress merge or rebase, inspect the supplied failure state before proceeding. Report unexpected changes as a blocker and preserve them.
2. Check each finding against the affected code and ticket requirements. Refute unsupported claims with evidence. Defer changes outside the assigned scope with a reason.
3. Fix confirmed defects at their cause. For conflicts, use [resolving-merge-conflicts](../../resolving-merge-conflicts/SKILL.md). Preserve both sides' required behavior and add a meaningful regression check when the defect warrants one. Report any missing verification seam.
4. Run the supplied verification commands from the assigned worktree:

   {{VERIFY_COMMANDS}}

   Fix failures caused by the assignment and report unrelated failures.
5. Commit the correction when the task rules assign that operation as part of the requested outcome. Otherwise return a frozen uncommitted candidate with its diff and file hashes. Return each finding marked fixed, refuted, or deferred, check results, and any remaining blocker. Leave integration and publication to the parent unless the task assigns them.

End with `CANDIDATE <full-sha>` for a commit or `SNAPSHOT <absolute-path> <manifest-sha256>` for a frozen uncommitted candidate. Use `NO_CANDIDATE <reason>` when no correction was produced. A candidate is not an acceptance verdict; report failed or incomplete checks.
