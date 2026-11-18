#!/usr/bin/env bash
# Remove one linked worktree, including ignored files it leaves behind, then prune.
# Usage: worktree-remove.sh <repo> <worktree-path>
# Refuses the main worktree and any path the repo does not list as a linked worktree.
set -euo pipefail

if [[ $# -ne 2 ]]; then
	echo "usage: worktree-remove.sh <repo> <worktree-path>" >&2
	exit 64
fi
repo=$1
target=$(realpath -m -- "$2")
main=$(git -C "$repo" worktree list --porcelain | sed -n '1s/^worktree //p')
listed=$(git -C "$repo" worktree list --porcelain | sed -n 's/^worktree //p' | tail -n +2)

if [[ $target == "$(realpath -m -- "$main")" ]]; then
	echo "worktree-remove: refusing to remove the main worktree $target" >&2
	exit 65
fi
if ! grep -Fxq -- "$target" < <(while read -r p; do realpath -m -- "$p"; done <<<"$listed"); then
	echo "worktree-remove: $target is not a linked worktree of $repo" >&2
	exit 65
fi

git -C "$repo" worktree remove --force -- "$target" || true
if [[ -e $target ]]; then
	rm -rf -- "$target"
fi
git -C "$repo" worktree prune
echo "removed $target"
