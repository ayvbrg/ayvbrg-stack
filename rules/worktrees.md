# Worktree preferences

Before creating, assigning, or cleaning up worktrees, read the canonical workspace's `docs/agents/worktrees.md`. It owns the storage root and directory format. Explicit user instructions and applicable repository instructions take precedence.

Resolve the canonical workspace from the caller's absolute workspace or configuration path, then the workspace instructions. In a linked Git worktree, use `git rev-parse --path-format=absolute --git-common-dir` and `git worktree list --porcelain` to locate the primary checkout and its workspace pointers. A copied preferences file in a worker checkout is not a separate configuration. Pass the absolute configuration path and workspace root to delegates.

When a new worktree is needed and preferences are missing, ask for the storage root and directory format using [setup's worktree step](../skills/setup-ayvbrg-skills/SKILL.md). Save the answer before creating a new worktree. Continue independent work or reuse a suitable existing worktree while the answer is pending. Preserve saved choices on repair; change them only at the user's request.

## Resolve a new directory

The workspace document records `Root` and `Format` as literal values. Expand a leading `~/` in Root to the current user's home. Resolve a relative Root against the canonical workspace, never a worker's current directory. Treat the values as data, without shell evaluation.

Format is a path relative to Root. Substitute these placeholders:

- `{repo}`: the primary checkout's directory name.
- `{task}`: a short name for the assignment.
- `{id}`: a fresh random identifier for this worktree, with at least eight hexadecimal characters.

Normalize repo and task values to lowercase letters, digits, and hyphens. Format must include `{id}` and, for a root shared by repositories, `{repo}`. Reject unknown placeholders, absolute formats, and `..` path components. Check that the resolved destination stays beneath Root and does not already exist. Generate another id on collision. Directory format does not set the Git branch name or base revision; use the calling workflow's choices for those.

Reuse a suitable existing worktree without moving it. For a new one, use a native worktree tool when it can honor the resolved directory; otherwise use `git worktree add` with that exact path. If the environment cannot honor the configured path, report that limitation and ask for an alternative before creating elsewhere. Record the actual path and branch in the task's existing work record, and give concurrent writers separate worktrees.

## Inspect and clean up

Use `git worktree list --porcelain` to discover actual worktrees, including ones outside the configured root. Preferences apply to new directories and do not authorize moving or deleting existing worktrees. Follow the calling cleanup workflow's ownership and preservation checks. For app-managed worktrees, use the app's archive operation when required by that environment.
