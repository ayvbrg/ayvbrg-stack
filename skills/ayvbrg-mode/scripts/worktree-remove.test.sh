#!/usr/bin/env bash
set -euo pipefail

script="$(cd "$(dirname "$0")" && pwd)/worktree-remove.sh"
fixture=$(mktemp -d)
fixture=$(cd "$fixture" && pwd -P)
trap 'rm -r -- "$fixture"' EXIT
export GIT_CONFIG_NOSYSTEM=1 GIT_CONFIG_GLOBAL=/dev/null
export GIT_AUTHOR_NAME=Fixture GIT_AUTHOR_EMAIL=fixture@example.test
export GIT_COMMITTER_NAME=Fixture GIT_COMMITTER_EMAIL=fixture@example.test
fail() { echo "FAIL: $*" >&2; exit 1; }

git init -q -b main "$fixture/repo"
printf 'build/\n' > "$fixture/repo/.gitignore"
git -C "$fixture/repo" add .gitignore
git -C "$fixture/repo" commit -q -m main
git -C "$fixture/repo" worktree add -q -b clean "$fixture/clean"
git -C "$fixture/repo" worktree add -q -b dirty "$fixture/dirty"
mkdir -p "$fixture/dirty/build"
touch "$fixture/dirty/build/artifact" "$fixture/dirty/untracked"

bash "$script" "$fixture/repo" "$fixture/clean" > /dev/null
[[ ! -e $fixture/clean ]] || fail "clean worktree survived"
bash "$script" "$fixture/repo" "$fixture/dirty" > /dev/null
[[ ! -e $fixture/dirty ]] || fail "worktree with ignored files survived"
git -C "$fixture/repo" worktree list --porcelain | grep -q "$fixture/dirty" && fail "worktree not pruned"
git -C "$fixture/repo" rev-parse -q --verify refs/heads/dirty > /dev/null || fail "branch ref lost"

mkdir "$fixture/stranger"
set +e
bash "$script" "$fixture/repo" "$fixture/stranger" 2>/dev/null; status=$?
set -e
[[ $status -eq 65 && -d $fixture/stranger ]] || fail "removed a path that is not a linked worktree"
set +e
bash "$script" "$fixture/repo" "$fixture/repo" 2>/dev/null; status=$?
set -e
[[ $status -eq 65 && -d $fixture/repo/.git ]] || fail "removed the main worktree"

echo "worktree-remove tests passed"
