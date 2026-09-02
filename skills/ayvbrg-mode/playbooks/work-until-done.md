# Work until done

You have a spec and its tickets. The tickets are a **task graph** with blocking
relationships, so there is always a **frontier** of tickets ready to grab. The
goal is a ready pull request per affected repo that implements the whole graph.

Keep subagent communication sparse. Point to the spec, tickets, research notes,
and previous commits. Do not duplicate information available at those pointers.

Run implementer subagents in the background when the harness supports it.

When the same defect class keeps showing up across tickets, edit the generating
prompt (`implement.md` or `RULES.md`) before dispatching more implementers.
Fix the process, not each instance by hand.

## Delegates

Read each prompt immediately before use and replace every placeholder. Set
`{{RULES}}` to the absolute path of
`references/work-until-done/RULES.md`.

Common placeholders use these meanings:

- `{{RULES}}`: absolute path of `RULES.md`
- `{{SCRATCH}}`: empty directory created outside every worktree
- `{{REPO}}`: repository name
- `{{WORKTREE_PATH}}`: absolute path of the role's worktree
- `{{BRANCH}}`: session or ticket branch
- `{{STANDARDS}}`: coding-standard paths, or `none`
- `{{NOTES}}`: shared exploration notes path, or `none`

Each prompt header lists its additional placeholders. These values need explicit definitions:

- `{{FINDINGS}}`: confirmed findings the fixer owns
- `{{GITHUB_VOICE}}`: repository-specific pull request voice requirements
- `{{REF_FORM}}`: tracker-reference wording required in the pull request
- `{{REVIEWED_SHA}}`: exact candidate SHA approved by review
- `{{REVIEW_NOTES}}`: confirmed review findings and fixes to mention, or `none`
- `{{VERIFICATION}}`: completed check results for the pull request body
- `{{VERIFY_COMMANDS}}`: exact commands the role must run

Use role specifications from `../references/delegates.md`:

- Exploration uses Cheap explorer.
- Implementers, mergers, and fixers use Heavy reasoning.
- Adversarial review starts Heavy reasoning and one available Diversity panel row from another model family with the same `review.md` brief.
- The over-engineering reviewer and pull request writer use Prose and judgment.

Put the `ayvbrg-mode` and principles reads at the top of every brief.

When the user names a provider for a delegate, run the named provider CLI skill and pass the substituted prompt as its brief.

| Role                    | Prompt                                                     | Writes               | Accepted result                                    |
| ----------------------- | ---------------------------------------------------------- | -------------------- | -------------------------------------------------- |
| Implement one ticket    | [implement.md](../references/work-until-done/implement.md) | its ticket worktree  | `CANDIDATE <sha>` or `NO_CANDIDATE`                |
| Merge one ticket        | [merge.md](../references/work-until-done/merge.md)         | the session worktree | `MERGED <sha>` or `NO_MERGE <reason>`              |
| Adversarial review      | [review.md](../references/work-until-done/review.md)       | nothing              | `APPROVED <sha>` or `REQUEST_CHANGES <sha>`        |
| Over-engineering review | [simplify.md](../references/work-until-done/simplify.md)   | nothing              | cut list ending in `net:` or `Lean already. Ship.` |
| Fix confirmed findings  | [fix.md](../references/work-until-done/fix.md)             | the session worktree | `CANDIDATE <sha>` or `NO_CANDIDATE`                |
| Open PR ready           | [pr.md](../references/work-until-done/pr.md)               | the repository       | `PR <url>` or `NO_PR <reason>`                     |

Create a scratch directory for every dispatch and render it into `{{SCRATCH}}`.
Verify the returned SHA, clean tree, checks, and removal of that exact scratch
directory before advancing.

## Steps

1. Read the spec and tickets until you can name each ticket's repo and blockers.
   A root with sibling clones is multi-repo; each ticket names its repo.

2. (optional) Dispatch an exploration subagent for codebase or docs legwork the
   tickets need. It saves markdown notes to a directory outside every repo
   (`mktemp -d`), readable by every later subagent.

3. Pick a kebab-case session slug. Per affected repo, create `sess/<slug>` with
   a session worktree under `.workspaces/<slug>/`. Symlink gitignored `.env`
   files from the clone into it. Done when each affected repo has a session
   branch and worktree.

4. Dispatch one implementer per frontier ticket, each in its own worktree under
   `.workspaces/<slug>/` on its own branch, in the background. Symlink the same
   `.env` files into each ticket worktree.

5. When an implementer finishes, dispatch a merger to merge its branch into
   that repo's session branch and run the repo's checks there. Push the session
   branch to origin yourself after each accepted merge; opening the pull
   request stays with step 8. Then remove the ticket worktree and branch.

6. A merge that unblocks tickets moves the frontier. Dispatch new implementers
   immediately. Repeat steps 4 through 6 until every ticket is merged or blocked.

7. Per repo whose tickets are all merged, run one review pass on the session
   worktree. Start the two adversarial delegates listed above with the same
   `review.md` brief. Add one over-engineering reviewer. Triage every report.
   Dispatch one fixer with confirmed findings and accepted cuts, then re-run
   the repo's checks.

8. Dispatch `pr.md` to open each PR ready. Never open a draft. Session
   worktrees and PR branches stay for local test runs. The human owns the
   merge. Done when each finished repo has a ready PR URL or a recorded blocker.

**Reply.** Pull request URLs, findings fixed and deferred, and any blocked
ticket with its evidence.
