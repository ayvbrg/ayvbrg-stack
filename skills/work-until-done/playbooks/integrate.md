### Integrate cleared candidates

**You own the integration tree. Merge only cleared candidates, then clear the
exact combined tree that will be published.**

#### 6. Merge the cleared batch

Merge issue branches into each integration worktree in dependency order:

```bash
git -C <root>/.workspaces/<slug>/<repo> merge --no-ff \
  -m "<commit_prefix> chore(session): merge <issue-ref>" \
  sess/<slug>-issue-<n>
```

When a merge conflicts, load `resolving-merge-conflicts` and follow it in the
integration worktree. The selected preset's product-edit rule owns who changes
conflicted files. The orchestrator verifies the resolution and completes the
merge through the `commit-push` commit operation with the session's commit
prefix. Run the step 4 gate after the batch merge. Treat a failure as an
integrated-scope gate finding and use that scope's fixer budget until the gate
passes.

After the gate passes, every merged issue worktree stops being required. Run
the Cleanup in `../delegation/CONTRACT.md` over the batch, then repeat steps 3
through 6 for the next dependency batch.

Complete step 6 when the integration SHA and verification output are in state,
every completed issue-repo scope is marked `merged`, and each of their
worktrees is either removed or kept against a recorded reason.

#### 7. Clear each integrated repo

Fetch `origin/main` for each repo. When it is not an ancestor of the integration
HEAD, merge it in the integration worktree, resolve conflicts through
`resolving-merge-conflicts`, commit through the `commit-push` commit operation,
and run the step 4 gate.

Then clear the combined tree. Run step 5 in this session's mode against
`origin/main` as base and the full integration SHA as candidate, with every
issue governing that repo. In the reviewed lane, seed the integrated scope's
ledger with the merged issue-candidate ledgers, preserving IDs and
dispositions.

Skip that clearing pass only when the repo merged one issue branch, absorbed no
base drift, and `git diff --quiet <cleared-candidate> <integration-head>`
succeeds. Step 5 already cleared that exact tree. Any base drift makes the pass
mandatory.

Record the cleared integration SHA as the repo's cleared candidate. Complete
step 7 when every affected repo has one. A blocked integrated scope blocks
publication.

**Complete when:** every affected repo has one cleared integration SHA against
the current `origin/main`, or a recorded blocker.
