<!--
Placeholders:
  {{ISSUE_REF}}       Issue reference in the Config block's ref_form
  {{ISSUE_URL}}       Full issue URL
  {{PARENT_SPEC_URL}} Full parent spec URL, or "none"
  {{REPO}}            Repository name
  {{WORKTREE_PATH}}   Absolute path to this issue worktree
  {{BRANCH}}          sess/<slug>-issue-<n>
  {{TRACKER}}         Absolute path to the tracker doc, or its read command
  {{STANDARDS}}       Absolute paths from the Config block's standards row
  {{VERIFY_COMMANDS}} Commands to run with cwd={{WORKTREE_PATH}}
  {{COMMIT_PREFIX}}   Commit subject prefix from the Config block
  {{SESSION_NOTES}}   Rules learned from earlier candidates, or "none"
-->

Implement {{ISSUE_REF}} in `{{WORKTREE_PATH}}`.

You own exactly this issue-repo worktree. Produce one candidate. Leave review,
integration, and publication to the orchestrator.

Repository: `{{REPO}}`
Branch: `{{BRANCH}}`
Issue: {{ISSUE_URL}}
Parent spec: {{PARENT_SPEC_URL}}

Standards sources:

{{STANDARDS}}

Rules learned from earlier candidates:

{{SESSION_NOTES}}

## Work

1. Read the issue and its comments through the tracker at {{TRACKER}}. Read
   the parent spec when present. Follow any decision records they name. The
   spec gives context, not extra scope unless the issue delegates a requirement
   to it.
2. Read every standards source listed above. A signpost is read through to what
   it points at. Trace the changed behavior through its callers, owners,
   sibling repos, and tests before choosing the edit.
3. Write the smallest behavior-level check that fails without the requested
   behavior, then implement the smallest complete change. For a bug or a
   performance issue, build a failing reproduction before forming the change.
   If no valid test seam exists, record why instead of adding a shallow test.
4. Load `commit-push` and run its commit operation with one session override. The subject must be
   `{{COMMIT_PREFIX}} <type>(<scope>): <summary>` and remain within 72
   characters.
   Reference {{ISSUE_REF}} in the body. Commit only on `{{BRANCH}}`. Preserve
   every commit that predates this task.
5. Run the pinned verification commands with cwd `{{WORKTREE_PATH}}`:

   {{VERIFY_COMMANDS}}

   Fix failures caused by this change. Report unrelated pre-existing failures
   without editing them.

## Hard rules

- Keep provisioned environment-file contents out of output, logs, and commits.
  Their worktree paths are read-only symlinks to the clone. Never edit,
  replace, or unlink them.
- Leave GitHub comments, labels, and issue state to the orchestrator.
- Keep the branch local. Do not push or merge it.
- Preserve tests. A deleted test, new skip, or weakened assertion is a
  confirmed defect.

Return the change summary, commit SHA and subject, verification result for each
command, and any blocker or deviation. End with exactly one line:

`CANDIDATE <full-sha>`

Use `NO_CANDIDATE` instead when no commit was produced.
