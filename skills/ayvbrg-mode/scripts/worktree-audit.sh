#!/usr/bin/env bash
# Read-only worktree prune audit. Classifies every git worktree by size, merge
# state, uncommitted work, remote/PR state, and the most recent chat that
# operated in it. Emits a table sorted by size with a suggested bucket. Never
# deletes anything; preservation and deletion decisions stay in the playbook.
#
# Usage: worktree-audit.sh [--history] [repo-path]
# --history uses the cleanup grant in rules/transcripts.md.
set -u

history=false
if [ "${1:-}" = --history ]; then history=true; shift; fi
repo="${1:-$(git rev-parse --show-toplevel 2>/dev/null)}"
[ -z "$repo" ] && { echo "not in a git repo; pass a repo path" >&2; exit 1; }
cd "$repo" || exit 1

# Main worktree is the first entry; everything else is a candidate.
worktrees=$(git worktree list --porcelain | sed -n 's/^worktree //p')
main_wt=$(printf '%s\n' "$worktrees" | head -1)

# origin/main drives the merge check. Best-effort; stale is fine for a first pass.
git fetch origin main --quiet 2>/dev/null || echo "warn: could not fetch origin/main; merged column may be stale" >&2

# PR state by branch, fetched once. Empty if gh is unavailable.
prs=$(mktemp)
gh pr list --author "@me" --state all --limit 1000 \
	--json number,state,headRefName 2>/dev/null > "$prs" || echo "[]" > "$prs"

claude_sessions="$HOME/.claude/projects"
codex_sessions="$HOME/.codex/sessions"
now=$(date +%s)
sessions=$(mktemp)
trap 'rm -f "$prs" "$sessions"' EXIT

project_matches() {
	local cwd="$1" project
	while IFS= read -r project; do
		case "$cwd" in "$project"|"$project"/*) return 0 ;; esac
	done <<< "$worktrees"
	return 1
}

index_history() {
	local project slug directory session cwd
	if [ -d "$claude_sessions" ]; then
		while IFS= read -r project; do
			slug=${project//\//-}
			directory="$claude_sessions/$slug"
			[ -d "$directory" ] || continue
			while IFS= read -r -d '' session; do
				printf 'claude\t%s\n' "$session"
			done < <(find "$directory" -type f -name '*.jsonl' -print0)
		done <<< "$worktrees"
	fi
	if [ -d "$codex_sessions" ]; then
		while IFS= read -r -d '' session; do
			cwd=$(head -1 "$session" | jq -er 'select(.type == "session_meta") | .payload.cwd | select(type == "string")' 2>/dev/null) || continue
			project_matches "$cwd" && printf 'codex\t%s\n' "$session"
		done < <(find "$codex_sessions" -type f -name '*.jsonl' -print0)
	fi
}

latest_project_session() {
	local worktree="$1" source session
	while IFS=$'\t' read -r source session; do
		if rg -q -F -e "${worktree}/" -e "${worktree}\"" "$session" 2>/dev/null; then
			printf '%s\t%s\n' "$(stat -f '%m' "$session" 2>/dev/null)" "$source"
		fi
	done < "$sessions" | sort -t$'\t' -k1,1nr | head -1
}

if [ "$history" = true ]; then
	index_history | sort -u > "$sessions"
	echo "History covers exact Claude project folders and Codex session metadata; check T3 Code, other session locations, and current task state separately." >&2
fi

printf "SIZE\tAGE\tMERGED\tDIRTY\tREMOTE\tPR\tLAST_CHAT\tBUCKET\tWORKTREE\n"

printf '%s\n' "$worktrees" | while IFS= read -r wt; do
	[ "$wt" = "$main_wt" ] && continue

	size=$(du -sh "$wt" 2>/dev/null | awk '{print $1}')
	head=$(git -C "$wt" rev-parse HEAD 2>/dev/null)
	head_ts=$(git -C "$wt" log -1 --format='%ct' HEAD 2>/dev/null || echo 0)
	age=$([ "$head_ts" -gt 0 ] 2>/dev/null && echo "$(( (now - head_ts) / 86400 ))d" || echo "?")

	# Squash-merged branches are not ancestors of main, so PR state is the
	# real signal; merge-base only catches fast-forward/rebase merges.
	git merge-base --is-ancestor "$head" origin/main 2>/dev/null && merged=YES || merged=no

	if ! porcelain=$(git -C "$wt" status --porcelain --untracked-files=all 2>/dev/null); then dirty=unknown
	elif [ -z "$porcelain" ]; then dirty=clean
	elif printf '%s\n' "$porcelain" | grep -qv '^??'; then
		dirty="wip:$(printf '%s\n' "$porcelain" | grep -cv '^??')"
	else dirty="untracked:$(printf '%s\n' "$porcelain" | grep -c '^??')"; fi

	branch=$(git -C "$wt" symbolic-ref --quiet --short HEAD 2>/dev/null || echo "")
	if [ -z "$branch" ]; then remote=detached
	elif git -C "$wt" show-ref --verify --quiet "refs/remotes/origin/$branch"; then
		[ "$(git -C "$wt" rev-parse "origin/$branch" 2>/dev/null)" = "$head" ] \
			&& remote=pushed \
			|| remote="ahead$(git -C "$wt" rev-list --count "origin/$branch..HEAD" 2>/dev/null)"
	else remote=no-remote; fi

	pr=$([ -n "$branch" ] && jq -r --arg b "$branch" \
		'.[] | select(.headRefName==$b) | "#\(.number)/\(.state)"' "$prs" 2>/dev/null | head -1)
	[ -z "$pr" ] && pr="-"

	chat_activity=""
	if [ "$history" = true ]; then chat_activity=$(latest_project_session "$wt"); fi
	last="-"; last_ts=0
	if [ -n "$chat_activity" ]; then
		last_ts=${chat_activity%%$'\t'*}
		source=${chat_activity#*$'\t'}
		last="$source:$(date -r "$last_ts" '+%Y-%m-%d' 2>/dev/null)"
	fi
	recent=$([ "$last_ts" -gt 0 ] 2>/dev/null && [ $(( (now - last_ts) / 86400 )) -le 4 ] && echo yes || echo no)

	case "$dirty" in wip:*) bucket=hold-wip ;; untracked:*|unknown) bucket=review-local-work ;; *)
		case "$pr" in *OPEN*) bucket=hold-open-pr ;; *)
			if [ "$recent" = yes ]; then bucket=verify-recent-chat
			elif [ "$merged" = YES ] || [ "$pr" != "-" ]; then bucket=safe
			else bucket=review; fi ;;
		esac ;;
	esac

	printf "%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\n" \
		"$size" "$age" "$merged" "$dirty" "$remote" "$pr" "$last" "$bucket" "$wt"
done | sort -t$'\t' -k1,1 -rh
