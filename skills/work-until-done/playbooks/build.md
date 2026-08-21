### Build

**You own candidate production. Give each scope one writer, gate what comes
back yourself, and merge it the moment it passes.**

#### 3. Implement each ready scope

A scope is ready when every scope it depends on is `merged`. Create its
worktree from the repo's current integration branch:

```bash
git -C <repo> worktree add <root>/.workspaces/<slug>/<repo>--<scope-id> \
  -b sess/<slug>-<scope-id> sess/<slug>
```

Use the hyphenated scope branch. A slash after `<slug>` conflicts with the
integration branch ref. Create the same read-only env symlinks and install
dependencies in each scope worktree.

Record the integration branch's full SHA as the scope's base. Dispatch one
fresh implementer per ready scope with `../prompts/implement.md`, in parallel
within the concurrency cap. Treat `NO_CANDIDATE` or zero new commits as an
implementation failure to retry once, then record as a blocker.

Complete step 3 for a scope when it has returned one full candidate SHA or has
a recorded blocker.

#### 4. Gate the candidate

Check the candidate in its worktree instead of trusting the report:

1. Confirm HEAD equals the returned full SHA and the tree is clean.
2. Confirm `git rev-list --count <base>..<candidate>` is nonzero.
3. Run the repo's pinned verification commands with the worktree as cwd.
4. Diff test files and scan added lines for `@pytest.mark.skip`, `pytest.skip`,
   `it.skip`, `test.skip`, `xit`, `xdescribe`, `describe.skip`, and
   `@Disabled`. A deleted test, new skip, or weakened assertion is a confirmed
   finding.
5. Map every acceptance criterion of the scope to changed code. An unmet
   criterion is a confirmed finding.

A candidate-caused verification failure is also a finding. The repo's lint and
type checks own house style.

A failing gate gets one fixer, dispatched with `../prompts/fix.md` carrying the
confirmed findings, then the gate runs again on the returned SHA. A second
failing gate marks the scope `blocked` with the candidate SHA, the failing
evidence, and the passes used. The same rule gates the integration tree in
step 5 and the fixed tree in step 6.

Complete step 4 when the candidate SHA and clean tree are recorded, every
pinned command passes, tests remain at least as strong, and every acceptance
criterion maps to the candidate.

#### 5. Merge it

Merge each gated scope into its repo's integration worktree as soon as its
gate passes, in dependency order:

```bash
git -C <root>/.workspaces/<slug>/<repo> merge --no-ff \
  -m "RALPH: chore(session): merge <scope-id>" \
  sess/<slug>-<scope-id>
```

When a merge conflicts, load `resolving-merge-conflicts` and follow it in the
integration worktree. When the user named an implementer provider, that
provider resolves the conflicted files through `../prompts/fix.md`; otherwise
the orchestrator resolves them. Complete the merge through the `commit-push`
commit operation with the session's commit prefix.

Run the step 4 gate on the integration tree. A failure is a finding against the
integration worktree under the same fixer rule.

Mark the scope `merged`, then remove its worktree and local branch:

```bash
git -C <repo> worktree remove <root>/.workspaces/<slug>/<repo>--<scope-id>
git -C <repo> branch -d sess/<slug>-<scope-id>
```

`git worktree remove` refuses a dirty tree. That refusal means the delegate
left work nobody recorded, so record and gate it before retrying. A `blocked`
scope keeps its worktree as evidence.

Dispatch every scope the merge made ready. Return to step 3 until no scope is
`planned`, `claimed`, or `implementing`.

**Complete when:** every scope is `merged` with its integration SHA and gate
output in state, or `blocked` with its evidence.
