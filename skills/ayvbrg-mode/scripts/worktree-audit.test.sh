#!/usr/bin/env bash
set -euo pipefail

script_dir=$(cd "$(dirname "$0")" && pwd)
fixture=$(mktemp -d)
fixture=$(cd "$fixture" && pwd -P)
trap 'rm -rf "$fixture"' EXIT
export GIT_CONFIG_NOSYSTEM=1 GIT_CONFIG_GLOBAL=/dev/null
export GIT_AUTHOR_NAME=Fixture GIT_AUTHOR_EMAIL=fixture@example.test
export GIT_COMMITTER_NAME=Fixture GIT_COMMITTER_EMAIL=fixture@example.test
unset PSTACK_TRANSCRIPTS_DIR
mkdir -p "$fixture/bin" "$fixture/history"
cat > "$fixture/bin/gh" <<'SH'
#!/bin/sh
printf '%s\n' "${AUDIT_TEST_PRS:-[]}"
SH
chmod +x "$fixture/bin/gh"
export PATH="$fixture/bin:$PATH"
git init -q --bare "$fixture/remote.git"
git init -q -b main "$fixture/repo"
git -C "$fixture/repo" commit -q --allow-empty -m main
git -C "$fixture/repo" remote add origin "$fixture/remote.git"
git -C "$fixture/repo" push -q origin main
git -C "$fixture/repo" symbolic-ref refs/remotes/origin/HEAD refs/remotes/origin/main
git -C "$fixture/repo" worktree add -q -b candidate "$fixture/candidate"
git -C "$fixture/candidate" commit -q --allow-empty -m candidate
git -C "$fixture/repo" push -q origin candidate:integration

audit() { bash "$script_dir/worktree-audit.sh" "$@" "$fixture/repo"; }
assert_row() {
	printf '%s\n' "$output" | awk -F '\t' -v merged="$1" -v bucket="$2" -v day="${3:--}" '
		$3 == merged && $7 == day && $8 == bucket { found=1 }
		END { exit !found }' || { printf 'unexpected audit output:\n%s\n' "$output" >&2; exit 1; }
}

output=$(audit)
assert_row no review-history
[[ "$output" == '# base: origin/main'* ]]
output=$(audit --base origin/integration)
assert_row YES review-history
git -C "$fixture/repo" show-ref --verify --quiet refs/remotes/origin/integration
output=$(audit -b candidate)
assert_row YES review-history
git -C "$fixture/repo" symbolic-ref refs/remotes/origin/HEAD refs/remotes/origin/integration
output=$(audit)
assert_row YES review-history
[[ "$output" == '# base: origin/integration'* ]]
git -C "$fixture/repo" symbolic-ref --delete refs/remotes/origin/HEAD
output=$(audit)
assert_row no review-history
git -C "$fixture/repo" update-ref refs/remotes/origin/master refs/remotes/origin/main
git -C "$fixture/repo" update-ref -d refs/remotes/origin/main
output=$(audit)
assert_row no review-history
[[ "$output" == '# base: origin/master'* ]]
git -C "$fixture/repo" update-ref -d refs/remotes/origin/master
output=$(audit -b candidate)
assert_row YES review-history
if audit > "$fixture/missing-base.log" 2>&1; then echo 'missing base unexpectedly accepted' >&2; exit 1; fi
if audit -b missing > "$fixture/invalid-base.log" 2>&1; then echo 'invalid base unexpectedly accepted' >&2; exit 1; fi
if bash "$script_dir/worktree-audit.sh" --base > "$fixture/missing-arg.log" 2>&1; then echo 'missing argument unexpectedly accepted' >&2; exit 1; fi

export PSTACK_TRANSCRIPTS_DIR="$fixture/history"
output=$(audit -b candidate)
assert_row YES safe
printf '%s/\n' "$fixture/candidate" > "$fixture/history/chat.jsonl"
touch -t 202001020000 "$fixture/history/chat.jsonl"
output=$(audit -b candidate)
assert_row YES safe 2020-01-02
touch "$fixture/history/chat.jsonl"
output=$(audit -b candidate)
assert_row YES verify-recent-chat "$(date '+%Y-%m-%d')"
export AUDIT_TEST_PRS='[{"number":7,"state":"OPEN","headRefName":"candidate"}]'
output=$(audit -b candidate)
assert_row YES hold-open-pr "$(date '+%Y-%m-%d')"
printf 'tracked\n' > "$fixture/candidate/tracked"
git -C "$fixture/candidate" add tracked
output=$(audit -b candidate)
assert_row YES hold-wip "$(date '+%Y-%m-%d')"
printf 'PASS worktree-audit fixtures (%s)\n' "$(uname -s)"
