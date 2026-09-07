# Push

Update the intended remote branch. Follow [Authorization](../../../rules/authorization.md), including any deployment triggered by the push.

1. Identify the current branch, destination repository, and remote branch from the task, repository instructions, and configured upstream. For an existing PR, verify that the destination is its writable head repository and branch. For a new branch without an upstream, use the repository's publication remote, or `origin` when none is specified. Resolve an ambiguous destination before writing, especially across forks.
2. When intended changes remain uncommitted, run [Commit](commit.md). Preserve unrelated working-tree and staged changes. Inspect the commits that would reach the destination and exclude unrelated work.
3. Fetch the destination and inspect its relationship to the local head. Preserve the branch's intended base and stack relationships. If the push needs reconciliation, resolve it within the task-owned branch scope before continuing.
4. Run the repository gate for the final changes being pushed, or reuse a recorded successful result that covers the final content and unchanged relevant inputs. Rerun affected checks when reconciliation, later edits, dependencies, or relevant test conditions invalidate that result. Required hooks and stricter repository or caller gates still apply. Record the verified local head SHA, commands, outcomes, any reused evidence and why it covers that head, and any check that could not run.
5. Push to the resolved destination. Use a normal push unless maintaining the task-owned branch required a history rewrite; then use `--force-with-lease`. After a failed lease, inspect the remote changes before retrying. Report authentication, permission, or protected-branch blockers.
6. Read the destination ref from the remote and confirm it equals the verified local head. Report a mismatch rather than claiming the push completed.

Complete when the destination branch matches the verified local head. Return the repository, remote branch, full head SHA, and verification result. Leave PR creation and metadata changes to [Publish a pull request](publish.md) when the caller is completing the full delivery workflow.
