<!--
Placeholders:
  {{RULES}}           Absolute path of prompts/RULES.md
  {{SCRATCH}}         Absolute path of an empty directory the orchestrator
                      created with mktemp -d outside every worktree
  {{TICKET_REF}}      Issue reference, or the ticket id from the spec
  {{TICKET}}          Absolute path or URL of the ticket
  {{SPEC}}            Absolute path or URL of the parent spec, or "none"
  {{NOTES}}           Absolute path of the shared exploration notes directory,
                      or "none"
  {{REPO}}            Repository name
  {{WORKTREE_PATH}}   Absolute path to this ticket's worktree
  {{BRANCH}}          sess/<slug>-<ticket-id>
  {{STANDARDS}}       Absolute paths of this repo's coding standards docs, or
                      "none"
  {{VERIFY_COMMANDS}} Commands to run with cwd={{WORKTREE_PATH}}
-->

Implement {{TICKET_REF}} in `{{WORKTREE_PATH}}`.

Read `{{RULES}}` first. You own exactly this worktree. Produce one candidate.
Keep the branch local.

Repository: `{{REPO}}`
Branch: `{{BRANCH}}`
Ticket: `{{TICKET}}`
Parent spec: `{{SPEC}}`
Exploration notes: `{{NOTES}}`

Standards:

{{STANDARDS}}

## Work

1. Read the ticket and the parent spec when present. Follow any decision
   records they name. The spec gives context, not extra scope, unless the
   ticket assigns a requirement to it. Read the exploration notes when present.
2. Read every standards file listed above. Trace the changed behavior through
   its callers, owners, sibling repos, and tests before choosing the edit.
3. Write the smallest behavior-level check that fails without the requested
   behavior, then implement the smallest complete change. For a bug or a
   performance issue, build a failing reproduction before forming the change.
   If no valid test seam exists, record why instead of adding a shallow test.
4. Commit on `{{BRANCH}}` per the rules file. Reference {{TICKET_REF}} in the
   body.
5. Run the pinned verification commands with cwd `{{WORKTREE_PATH}}`:

   {{VERIFY_COMMANDS}}

   Fix failures caused by this change. Report unrelated pre-existing failures
   without editing them.

Return the change summary, commit SHA and subject, verification result for each
command, and any blocker or deviation. End with exactly one line:

`CANDIDATE <full-sha>`

Use `NO_CANDIDATE` instead when no commit was produced.
