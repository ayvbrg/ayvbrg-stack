# Work-until-done task rules

Follow the assigned scope and applicable repository instructions. Other agents may work concurrently; preserve their edits. Use the assigned worktree as your write boundary and command working directory. Finish the assignment yourself without further delegation.

Read the supplied tracker references or snapshots and follow relevant context links within scope. If an input is inaccessible or stale enough to affect the result, report it instead of guessing. The parent owns integration and publication unless the brief explicitly assigns those operations to you.

Use [commit-push](../../../commit-push/SKILL.md) with its commit operation for implementation work. Its commit conventions and the repository's instructions apply. Preserve commits that predate the assignment. Review assignments are read-only and do not commit.

Treat provisioned environment files as read-only. Keep their contents out of output, logs, and commits. Preserve test coverage; flag deleted or weakened checks for review against the ticket's requirements.

When `{{SCRATCH}}` names a directory, use it for disposable artifacts. Keep required result files in the worktree. Return verification receipts or durable links before removing scratch content, and remove only artifacts you own. Report remaining artifacts that the parent needs to retain or clean up.
