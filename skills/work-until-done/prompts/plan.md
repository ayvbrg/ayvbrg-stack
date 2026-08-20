<!--
Placeholders:
  {{ISSUES}}       List of issue refs, URLs, titles, labels, bodies, and
                   comments. The planner needs the full set to find
                   dependencies.
  {{SESSION_SLUG}} Proposed session slug. The planner may revise it.
  {{REPOS}}        Repo names and absolute clone paths from the Config block
  {{STANDARDS}}    Absolute paths from the Config block's standards row
-->

Plan an implementation session.

You own scope and dependency routing only. Inspect the clones read-only. Leave
claims, worktrees, edits, and tracker writes to the orchestrator.

Session slug: `{{SESSION_SLUG}}`

Repos in scope:

{{REPOS}}

Issues:

{{ISSUES}}

Read every standards source below first, following its architecture, domain,
decision-record, and repo-instruction pointers only where the issue set makes
them relevant.

{{STANDARDS}}

For every issue:

1. Inspect the clones read-only and name each affected repo. Each repo is one
   issue-repo implementation scope. Trace sibling repos before excluding a
   REST, DTO, websocket, history, database, queue, worker, or UI contract.
2. Identify true dependencies. A dependency exists when another issue needs a
   contract, schema, route, event, or migration this issue introduces. Shared
   files alone do not create a dependency.
3. Sketch the files likely to change. Flag heavy overlap within a batch so the
   orchestrator expects a merge conflict.

Group independent issues into parallel batches. Put uncertain dependencies in
separate batches.

When the session has more than four issues, choose one pilot from the first
batch. Pick a medium-sized issue in the repo with the most session work. The
pilot must exercise implementation, verification, and review before the other
issues start.

Return:

- the final session slug
- a batch-ordered table with columns `Issue`, `Repos`, `Expected files`, and
  `Approach`
- the dependency that separates each batch
- the pilot, when required
- every issue too vague to implement, with the missing decision

The plan is complete when every issue has issue-repo scopes, a batch, an
implementation sketch, and a clear dependency reason.
