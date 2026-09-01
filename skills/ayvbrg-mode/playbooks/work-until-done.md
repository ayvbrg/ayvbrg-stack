### Work until done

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

Use these direct delegate calls:

- Exploration calls `omp-cli` with model `opencode-go/glm-5.3-flash` and effort
  `high`.
- Implementers, mergers, and fixers call `codex-cli` with model `gpt-5.6-sol`
  and effort `high`.
- Adversarial review starts these two delegates together with the same
  `review.md` brief:
  - Call the Skill tool with `codex-cli`, model `gpt-5.6-sol`, and effort
    `xhigh`.
  - Call the Skill tool with `claude-code-cli`, model `opus`, and no effort
    override.
- The over-engineering reviewer and pull request writer call
  `claude-code-cli` with model `fable` and no effort override.

Put the `ayvbrg-mode` and principles reads at the top of every brief.

When the user names a provider for a delegate, Call the Skill tool with
`<provider-cli-skill>` and pass the substituted prompt as its brief.

| Role                    | Prompt                                                     | Writes               | Accepted result                                    |
| ----------------------- | ---------------------------------------------------------- | -------------------- | -------------------------------------------------- |
| Implement one ticket    | [implement.md](../references/work-until-done/implement.md) | its ticket worktree  | `CANDIDATE <sha>` or `NO_CANDIDATE`                |
| Merge one ticket        | [merge.md](../references/work-until-done/merge.md)         | the session worktree | `MERGED <sha>` or `NO_MERGE <reason>`              |
| Adversarial review      | [review.md](../references/work-until-done/review.md)       | nothing              | `APPROVED <sha>` or `REQUEST_CHANGES <sha>`        |
| Over-engineering review | [simplify.md](../references/work-until-done/simplify.md)   | nothing              | cut list ending in `net:` or `Lean already. Ship.` |
| Fix confirmed findings  | [fix.md](../references/work-until-done/fix.md)             | the session worktree | `CANDIDATE <sha>` or `NO_CANDIDATE`                |
| Open PR ready           | [pr.md](../references/work-until-done/pr.md)               | the repository       | `PR <url>` or `NO_PR <reason>`                     |

Create a scratch directory for every dispatch and render it into `{{SCRATCH}}`.
A returned summary is a claim. Verify the SHA, clean tree, and checks before
advancing. Accept a return only when that exact scratch directory no longer
exists.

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
   `review.md` brief in separate contexts. Add one
   over-engineering reviewer. Triage every report. Dispatch one fixer with every
   confirmed finding and every accepted cut, then re-run the repo's checks.

8. Dispatch `pr.md` to open each PR ready. Never open a draft. Session
   worktrees and PR branches stay for local test runs. The human owns the
   merge. Done when each finished repo has a ready PR URL or a recorded blocker.

**Reply.** Pull request URLs, findings fixed and deferred, and any blocked
ticket with its evidence.
