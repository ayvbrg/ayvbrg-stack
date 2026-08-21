<!--
Placeholders:
  {{RULES}}           Absolute path of prompts/RULES.md
  {{SCRATCH}}         Absolute path of an empty directory the orchestrator
                      created with mktemp -d outside every worktree
  {{SCOPE_REF}}       Issue reference in the Config block's ref_form, or the
                      spec section name for a spec-derived scope
  {{SCOPE_FILE}}      Absolute path of inputs/issue-<n>.md or inputs/scope-<n>.md
  {{SPEC_FILE}}       Absolute path of inputs/spec-<n>.md, or "none"
  {{REPO}}            Repository name
  {{WORKTREE_PATH}}   Absolute path to this scope's worktree
  {{BRANCH}}          sess/<slug>-<scope-id>
  {{STANDARDS}}       Absolute path of inputs/standards.md
  {{VERIFY_COMMANDS}} Commands to run with cwd={{WORKTREE_PATH}}
-->

Implement {{SCOPE_REF}} in `{{WORKTREE_PATH}}`.

Read `{{RULES}}` first. You own exactly this worktree. Produce one candidate.
Keep the branch local.

Repository: `{{REPO}}`
Branch: `{{BRANCH}}`
Scope: `{{SCOPE_FILE}}`
Parent spec: `{{SPEC_FILE}}`

Standards list:

{{STANDARDS}}

## Work

1. Read the scope file and the parent spec when present. Follow any decision
   records they name. The spec gives context, not extra scope, unless the
   scope assigns a requirement to it.
2. Read every file in the standards list. Trace the changed behavior through
   its callers, owners, sibling repos, and tests before choosing the edit.
3. Write the smallest behavior-level check that fails without the requested
   behavior, then implement the smallest complete change. For a bug or a
   performance issue, build a failing reproduction before forming the change.
   If no valid test seam exists, record why instead of adding a shallow test.
4. Commit on `{{BRANCH}}` per the rules file. Reference {{SCOPE_REF}} in the
   body.
5. Run the pinned verification commands with cwd `{{WORKTREE_PATH}}`:

   {{VERIFY_COMMANDS}}

   Fix failures caused by this change. Report unrelated pre-existing failures
   without editing them.

Return the change summary, commit SHA and subject, verification result for each
command, and any blocker or deviation. End with exactly one line:

`CANDIDATE <full-sha>`

Use `NO_CANDIDATE` instead when no commit was produced.
