### Build and gate candidates

**You own candidate production. Give each issue-repo scope one writer, then
gate the returned artifact yourself.**

#### 3. Implement one dependency batch

Create one worktree for each issue-repo scope from that repo's current
integration branch:

```bash
git -C <repo> worktree add <root>/.workspaces/<slug>/<repo>--issue-<n> \
  -b sess/<slug>-issue-<n> sess/<slug>
```

Use the hyphenated issue branch. A slash after `<slug>` conflicts with the
integration branch ref. Create the same read-only env symlinks and install
dependencies in each issue worktree.

For sessions larger than four issues, send the planned pilot through
implementation, the gate, and its step 5 lane before dispatching the rest.
Correct any workflow or prompt problem the pilot exposes.

Record the integration branch's full SHA as the scope's review base. Dispatch
one fresh implementer per issue-repo scope with `../prompts/implement.md`.
Scopes with separate worktrees may run in parallel within the concurrency cap.
Treat
`NO_CANDIDATE` or zero new commits as an implementation failure to retry or
report.

Complete step 3 when every issue-repo scope in the batch has returned one full
candidate SHA or has a recorded blocker.

#### 4. Gate each issue candidate

Check the candidate in its issue worktree instead of trusting the report:

1. Confirm HEAD equals the returned full SHA and the tree is clean.
2. Confirm `git rev-list --count <base>..<candidate>` is nonzero.
3. Run the repo's pinned verification commands.
4. Diff test files and scan added lines for `@pytest.mark.skip`, `pytest.skip`,
   `it.skip`, `test.skip`, `xit`, `xdescribe`, `describe.skip`, and
   `@Disabled`. A deleted test, new skip, or weakened assertion is a confirmed
   finding.
5. Map every acceptance criterion in the governing issues to changed code. An
   unmet criterion is a confirmed finding.

A candidate-caused verification failure is also a gate finding. The repo's
lint and type checks own house style.

A gate finding bypasses reviewers. Record it in the review ledger, dispatch a
fixer with `../prompts/fix.md`, spend one scope fixer pass, and gate the
returned candidate again. Repeat until the gate passes or the scope exhausts
the fixer budget its lane sets, which hands the scope to step 5 in this
session's mode.

Complete step 4 when the candidate SHA and clean tree are recorded, every
pinned command passes, tests remain at least as strong, and every acceptance
criterion maps to the candidate.

**Complete when:** every scope has a gated candidate SHA or a recorded blocker.
