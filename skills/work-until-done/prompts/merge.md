<!--
Placeholders:
  {{RULES}}             Absolute path of prompts/RULES.md
  {{SCRATCH}}           Absolute path of an empty directory the orchestrator
                        created with mktemp -d outside every worktree
  {{REPO}}              Repository name
  {{SESSION_WORKTREE}}  Absolute path to the session (PR branch) worktree
  {{SESSION_BRANCH}}    sess/<slug>
  {{TICKET_BRANCH}}     sess/<slug>-<ticket-id>
  {{TICKET_REF}}        Issue reference, or the ticket id from the spec
  {{VERIFY_COMMANDS}}   Commands to run with cwd={{SESSION_WORKTREE}}
-->

Merge `{{TICKET_BRANCH}}` into `{{SESSION_BRANCH}}` in `{{SESSION_WORKTREE}}`.

Read `{{RULES}}` first. You own the session worktree only. Keep the branch
local; the orchestrator removes the ticket worktree after you succeed.

Repository: `{{REPO}}`
Session branch: `{{SESSION_BRANCH}}`
Ticket branch: `{{TICKET_BRANCH}}`
Ticket: `{{TICKET_REF}}`

## Merge

1. Confirm the session worktree is on `{{SESSION_BRANCH}}` and clean.
2. Merge the ticket branch:

   ```bash
   git -C {{SESSION_WORKTREE}} merge --no-ff \
     -m "RALPH: chore(session): merge {{TICKET_REF}}" \
     {{TICKET_BRANCH}}
   ```

3. When the merge conflicts, load `resolving-merge-conflicts` and resolve them
   in the session worktree. Commit per the rules file.
4. Run the pinned verification commands with cwd `{{SESSION_WORKTREE}}`:

   {{VERIFY_COMMANDS}}

   Fix failures caused by this merge. Report unrelated pre-existing failures
   without editing them.

Return the merge commit SHA and subject, and each verification result. End with
exactly one line:

`MERGED <full-sha>`

Use `NO_MERGE <reason>` instead when the merge or checks could not complete.
