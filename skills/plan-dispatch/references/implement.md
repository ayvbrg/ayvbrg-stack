# Implementation brief

Fill the repository, branch, worktree, task-rules path, ticket reference and content, spec reference or content, notes, applicable standards, verification commands, and scratch path. Use `none` for optional inputs. Tracker snapshots must include their source reference and retrieval time. Scratch: `{{SCRATCH}}`

Implement {{TICKET_REF}} in `{{WORKTREE_PATH}}`.

Read `{{RULES}}` first. You own exactly this worktree. Produce one candidate. Keep the branch local.

Repository: `{{REPO}}` Branch: `{{BRANCH}}` Ticket: `{{TICKET}}` Parent spec: `{{SPEC}}` Exploration notes: `{{NOTES}}`

Standards:

{{STANDARDS}}

## Work

1. Read the ticket and the parent spec when present. Follow any decision records they name. The spec gives context, not extra scope, unless the ticket assigns a requirement to it. Read the exploration notes when present.
2. Read applicable standards listed above. Trace the changed behavior through its callers, owners, sibling repos, and tests before choosing the edit.
3. Write the smallest behavior-level check that fails without the requested behavior, then implement the smallest complete change. For a bug or a performance issue, build a failing reproduction before forming the change. If no valid test seam exists, record why instead of adding a shallow test.
4. Commit on `{{BRANCH}}` when the brief assigns that operation as part of the requested outcome, per the rules file. Reference {{TICKET_REF}} in the body. Otherwise preserve the local candidate and return its diff and file hashes.
5. Run the pinned verification commands with cwd `{{WORKTREE_PATH}}`:

   {{VERIFY_COMMANDS}}

   Fix failures caused by this change. Report unrelated pre-existing failures and leave them.

Return the change summary, commit SHA and subject, verification result for each command, and any blocker or deviation. End with exactly one line:

`CANDIDATE <full-sha>`

Use `SNAPSHOT <absolute-path> <manifest-sha256>` for a frozen uncommitted candidate. Use `NO_CANDIDATE` when neither candidate was produced.
