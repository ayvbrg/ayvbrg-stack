<!--
Placeholders:
  {{RULES}}       Absolute path of prompts/RULES.md
  {{SCRATCH}}     Absolute path of an empty directory the orchestrator created
                  with mktemp -d outside every worktree
  {{WORK}}         Every issue with ref, URL, title, labels, body, and
                   comments; or the spec text when the session has no issues.
                   The full set is required to find dependencies.
  {{SESSION_SLUG}} Proposed session slug. This task may revise it.
  {{REPOS}}        Repo names and absolute clone paths from the Config block
  {{STANDARDS}}    Absolute paths from the Config block's standards row
-->

Plan an implementation session.

Read `{{RULES}}` first. Plan scopes and dependencies only. Inspect the clones
read-only. Do not create claims, worktrees, edits, or tracker writes.

Session slug: `{{SESSION_SLUG}}`

Repos in scope:

{{REPOS}}

Work:

{{WORK}}

Read every standards source below first, following its architecture, domain,
decision-record, and repo-instruction pointers only where the work makes them
relevant.

{{STANDARDS}}

Split the work into scopes. A scope is one unit of work in one repo with its
own acceptance criteria. An issue becomes one scope per repo it touches. A
spec becomes the smallest set of scopes whose criteria together cover it, each
one buildable and testable on its own.

For every scope:

1. Inspect the clones read-only and confirm the repo. Trace sibling repos
   before excluding a REST, DTO, websocket, history, database, queue, worker,
   or UI contract.
2. Write its acceptance criteria. Copy them from the issue when it has them;
   derive them from the spec otherwise.
3. Name what it depends on. A dependency exists when this scope needs a
   contract, schema, route, event, or migration another scope introduces.
   Shared files alone do not create a dependency. Flag heavy overlap as a
   merge-conflict risk.
4. Sketch the files likely to change and the approach.

Return:

- the final session slug
- a table with columns `Scope`, `Repo`, `Source`, `Acceptance criteria`,
  `Depends on`, `Expected files`, and `Approach`, ordered so every scope
  appears after the scopes it depends on
- every scope too vague to implement, with the missing decision

The plan is complete when every scope has a repo, criteria, a dependency list,
and an approach, and the criteria together cover every issue or the whole spec.
End with `Scratch removed: {{SCRATCH}}`.
