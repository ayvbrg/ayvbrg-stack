# Plan-dispatch leaf rules

Follow the assigned scope and applicable repository instructions. Other agents may work concurrently; preserve their edits. Use the assigned worktree as your write boundary and command working directory. Finish the assignment yourself without further delegation.

Read the supplied tracker references or snapshots and follow relevant context links within scope. If an input is inaccessible or stale enough to affect the result, report it instead of guessing. The parent owns integration and publication unless the brief or requested workflow assigns those operations to you.

When the brief assigns commits as part of the requested outcome, use [commit-push](../../commit-push/SKILL.md) with its commit operation. Otherwise return local changes, a diff, and file hashes for a frozen review snapshot. Preserve commits that predate the assignment. Review assignments are read-only and do not commit.

Treat provisioned environment files as read-only. Keep their contents out of output, logs, and commits. Preserve test coverage; flag deleted or weakened checks for review against the ticket's requirements.

When `{{SCRATCH}}` names a directory, use it for disposable artifacts. Keep required result files in the worktree. Return verification receipts or durable links before removing scratch content, and remove only artifacts you own. Report remaining artifacts that the parent needs to retain or clean up.

Read only your own internal directory. Return findings to the worker session; it owns ticket progress and coordinator messages. The brief must explicitly assign any shared document or media file you may edit.
