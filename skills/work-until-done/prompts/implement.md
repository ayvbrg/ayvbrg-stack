<!--
Placeholders:
  {{ISSUE_REF}}       Issue reference in the Config block's ref_form
  {{ISSUE_URL}}       Full issue URL
  {{ISSUE_FILE}}      Absolute path of inputs/issue-<n>.md
  {{PARENT_SPEC_URL}} Full parent spec URL, or "none"
  {{SPEC_FILE}}       Absolute path of inputs/spec-<n>.md, or "none"
  {{REPO}}            Repository name
  {{WORKTREE_PATH}}   Absolute path to this issue worktree
  {{BRANCH}}          sess/<slug>-issue-<n>
  {{STANDARDS}}       Absolute path of inputs/standards.md
  {{VERIFY_COMMANDS}} Commands to run with cwd={{WORKTREE_PATH}}
  {{COMMIT_PREFIX}}   Commit subject prefix from the Config block
  {{SESSION_NOTES}}   Rules learned from earlier candidates, or "none"
-->

Implement {{ISSUE_REF}} in `{{WORKTREE_PATH}}`.

You own exactly this issue-repo worktree. Produce one candidate. Leave review,
integration, and publication to the orchestrator.

Repository: `{{REPO}}`
Branch: `{{BRANCH}}`
Issue: {{ISSUE_URL}}, materialised at `{{ISSUE_FILE}}`
Parent spec: {{PARENT_SPEC_URL}}, materialised at `{{SPEC_FILE}}`

Standards list:

{{STANDARDS}}

Rules learned from earlier candidates:

{{SESSION_NOTES}}

## Work

1. Read the issue and its comments from `{{ISSUE_FILE}}`, and the parent spec
   from `{{SPEC_FILE}}` when present. Do not fetch them from the tracker; the
   files are current. Follow any decision records they name. The spec gives
   context, not extra scope unless the issue delegates a requirement to it.
2. Read every file named in the standards list. The list is closed: the
   orchestrator already followed its signposts, so read nothing further from
   docs. Trace the changed behavior through its callers, owners, sibling
   repos, and tests before choosing the edit.
3. Write the smallest behavior-level check that fails without the requested
   behavior, then implement the smallest complete change. For a bug or a
   performance issue, build a failing reproduction before forming the change.
   If no valid test seam exists, record why instead of adding a shallow test.
4. Load `commit-push` and run its commit operation with one session override. The subject must be
   `{{COMMIT_PREFIX}} <type>(<scope>): <summary>` and remain within 72
   characters.
   Reference {{ISSUE_REF}} in the body. Commit only on `{{BRANCH}}`. Preserve
   every commit that predates this task.
   The body uses the `commit-push` bullet sections `Summary:`, `Rationale:`,
   and `Tests:` only. No prose paragraphs and no `Co-authored-by` trailer.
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

## Context rules

Every byte a command prints stays in your context for the rest of the run.

- Read by range: `sed -n 'a,bp' <file>` or `rg -n -C3 <pattern> <path>`. Never
  `cat`, `nl -ba`, or otherwise print a whole file.
- `git diff --stat` first, then `git diff -- <file>` for the files you need.
- Run tests and linters synchronously with output redirected to a file, then
  `tail` or `rg` that file. Never poll a background process.
- Run pre-commit on changed files only (`pre-commit run --files ...`); run
  `--all-files` once, before the final commit.
- Read each input once and keep notes. Do not re-read a file to remember it.

Return the change summary, commit SHA and subject, verification result for each
command, and any blocker or deviation. End with exactly one line:

`CANDIDATE <full-sha>`

Use `NO_CANDIDATE` instead when no commit was produced.
