#!/usr/bin/env bash
set -euo pipefail

lock_cmd="$(cd "$(dirname "$0")" && pwd)/plan-index-lock"
root=$(mktemp -d)
trap 'rm -r -- "$root"' EXIT
mkdir -p "$root/.plans"
lock="$root/.plans/.index-write-lock"
fail() { echo "FAIL: $*" >&2; exit 1; }

out=$("$lock_cmd" "$root" s1 sh -c 'cat .plans/.index-write-lock/owner')
grep -qx 'session=s1' <<<"$out" || fail "owner file missing session"
[[ ! -e $lock ]] || fail "lock left behind after success"

out=$("$lock_cmd" "$root" s1 cat <<'TXT'
stdin reached the command
TXT
)
[[ $out == "stdin reached the command" ]] || fail "stdin not passed through: $out"

set +e
"$lock_cmd" "$root" s1 sh -c 'exit 3'
status=$?
set -e
[[ $status -eq 3 ]] || fail "command status not propagated: $status"
[[ ! -e $lock ]] || fail "lock left behind after failure"

mkdir "$lock"
printf 'session=other\n' > "$lock/owner"
set +e
err=$("$lock_cmd" "$root" s1 touch "$root/ran" 2>&1)
status=$?
set -e
[[ $status -eq 75 ]] || fail "contention status: $status"
grep -q 'session=other' <<<"$err" || fail "contention did not report owner"
[[ ! -e $root/ran ]] || fail "command ran without the lock"
[[ -e $lock/owner ]] || fail "contention removed another holder's lock"

echo "plan-index-lock tests passed"
