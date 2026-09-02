# Merge brief

<!-- Additional placeholders: SESSION_WORKTREE, SESSION_BRANCH, TICKET_BRANCH, TICKET_REF, VERIFY_COMMANDS. -->
Scratch: `{{SCRATCH}}`

Merge `{{TICKET_BRANCH}}` into `{{SESSION_BRANCH}}` in `{{SESSION_WORKTREE}}`.

Read `{{RULES}}` first. You own the session worktree only. Keep the branch
local.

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

3. When the merge conflicts, run the **resolving-merge-conflicts** skill and resolve them
   in the session worktree. Commit per the rules file.
4. Run the pinned verification commands with cwd `{{SESSION_WORKTREE}}`:

   {{VERIFY_COMMANDS}}

   Fix failures caused by this merge. Report unrelated pre-existing failures
   and leave them.

Return the merge commit SHA and subject, and each verification result. End with
exactly one line:

`MERGED <full-sha>`

Use `NO_MERGE <reason>` instead when the merge or checks could not complete.
