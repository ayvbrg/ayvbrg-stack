# Worktree preferences

Before creating, assigning, or cleaning up worktrees, read the canonical workspace's `docs/agents/worktrees.md`. It owns the storage root and directory format. Explicit user instructions and applicable repository instructions take precedence.

Resolve the canonical workspace from the caller's absolute workspace or configuration path, then the workspace instructions. In a linked Git worktree, use `git rev-parse --path-format=absolute --git-common-dir` and `git worktree list --porcelain` to locate the primary checkout and its workspace pointers. A copied preferences file in a worker checkout is not a separate configuration. Pass the absolute configuration path and workspace root to delegates.

Reuse a suitable existing worktree. When preferences are missing, use the host's managed worktree facility. Outside a managed host, default to `.worktrees` under the canonical workspace with format `{task}-{id}` and record that choice. Before creating a worktree inside the repository, ensure its root is ignored. For the default `.worktrees`, add `/.worktrees/` to the canonical repository’s Git exclude file from `git rev-parse --git-path info/exclude` when not already ignored. Setup can change these defaults later; missing preferences do not block work.

## Resolve a new directory

The workspace document records `Root` and `Format` as literal values. Expand a leading `~/` in Root to the current user's home. Resolve a relative Root against the canonical workspace, never a worker's current directory. Treat the values as data, without shell evaluation.

Format is a path relative to Root. Substitute these placeholders:

- `{repo}`: the primary checkout's directory name.
- `{task}`: a short name for the assignment.
- `{id}`: a fresh random identifier for this worktree, with at least eight hexadecimal characters.

Normalize repo and task values to lowercase letters, digits, and hyphens. Format must include `{id}` and, for a root shared by repositories, `{repo}`. Reject unknown placeholders, absolute formats, and `..` path components. Check that the resolved destination stays beneath Root and does not already exist. Generate another id on collision. Directory format does not set the Git branch name or base revision; use the calling workflow's choices for those.

For a new worktree, use the command the workspace preferences name, such as `ayws new`, for your own checkout and for every delegate's. Without a named command, use the host's managed facility when required. In T3, `delegate_task` with `isolation: "worktree"` then owns a child's checkout and location. Otherwise use a native tool that honors the configured directory or `git worktree add` at that path. If the host requires its own location, use it and report the actual path. Give concurrent writers separate worktrees and branches. Preserve existing worktrees in place.

## Inspect and clean up

Use `git worktree list --porcelain` to discover actual worktrees, including ones outside the configured root. Preferences apply to new directories and do not authorize moving or deleting existing worktrees. Follow the calling cleanup workflow's ownership and preservation checks. For app-managed worktrees, use the app's archive operation when required by that environment.
