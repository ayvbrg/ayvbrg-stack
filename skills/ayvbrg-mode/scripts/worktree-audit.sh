#!/usr/bin/env bash
# Read-only worktree prune audit. Classifies every git worktree by size, merge
# state, uncommitted work, remote/PR state, and the most recent chat that
# operated in it. Emits a table sorted by size with a suggested bucket. Never
# deletes anything; deletion stays a human-gated step in the playbook.
#
# Usage: worktree-audit.sh [repo-path]   (defaults to the current repo)
set -u

repo="${1:-$(git rev-parse --show-toplevel 2>/dev/null)}"
[ -z "$repo" ] && { echo "not in a git repo; pass a repo path" >&2; exit 1; }
cd "$repo" || exit 1

# Main worktree is the first entry; everything else is a candidate.
main_wt=$(git worktree list --porcelain | awk '/^worktree /{print $2; exit}')

# origin/main drives the merge check. Best-effort; stale is fine for a first pass.
git fetch origin main --quiet 2>/dev/null || echo "warn: could not fetch origin/main; merged column may be stale" >&2

# PR state by branch, fetched once. Empty if gh is unavailable.
prs=$(mktemp)
gh pr list --author "@me" --state all --limit 1000 \
	--json number,state,headRefName 2>/dev/null > "$prs" || echo "[]" > "$prs"

claude_sessions="$HOME/.claude/projects"
codex_sessions="$HOME/.codex/sessions"
cursor_sessions="$HOME/.cursor/acp-sessions"
cursor_workspaces="$HOME/Library/Application Support/Cursor/User/workspaceStorage"
opencode_db="$HOME/.local/share/opencode/opencode.db"
now=$(date +%s)

latest_text_session() {
	root=$1
	worktree=$2
	[ -d "$root" ] || return
	rg -l -0 -F -e "${worktree}/" -e "${worktree}\"" "$root" 2>/dev/null \
		| while IFS= read -r -d '' path; do stat -f '%m' "$path" 2>/dev/null; done \
		| sort -rn | head -1
}

latest_cursor_session() {
	worktree=$1
	{
		if [ -d "$cursor_sessions" ]; then
			find "$cursor_sessions" -name meta.json -print0 2>/dev/null \
				| while IFS= read -r -d '' meta; do
					jq -e --arg wt "$worktree" '(.cwd // "") == $wt or ((.cwd // "") | startswith($wt + "/"))' "$meta" >/dev/null 2>&1 \
						&& stat -f '%m' "$meta" 2>/dev/null
				done
		fi
		if [ -d "$cursor_workspaces" ]; then
			find "$cursor_workspaces" -name workspace.json -print0 2>/dev/null \
				| while IFS= read -r -d '' workspace; do
					jq -e --arg uri "file://${worktree}" '.folder == $uri' "$workspace" >/dev/null 2>&1 \
						&& stat -f '%m' "$(dirname "$workspace")/state.vscdb" 2>/dev/null
				done
		fi
	} | sort -rn | head -1
}

latest_opencode_session() {
	worktree=$1
	[ -f "$opencode_db" ] && command -v sqlite3 >/dev/null 2>&1 || return
	sql_worktree=${worktree//\'/\'\'}
	sqlite3 -readonly "$opencode_db" \
		"SELECT COALESCE(MAX(time_updated / 1000), 0) FROM session WHERE directory = '$sql_worktree' OR directory LIKE '$sql_worktree/%';" \
		2>/dev/null
}

printf "SIZE\tAGE\tMERGED\tDIRTY\tREMOTE\tPR\tLAST_CHAT\tBUCKET\tWORKTREE\n"

git worktree list --porcelain | awk '/^worktree /{print $2}' | while read -r wt; do
	[ "$wt" = "$main_wt" ] && continue

	size=$(du -sh "$wt" 2>/dev/null | awk '{print $1}')
	head=$(git -C "$wt" rev-parse HEAD 2>/dev/null)
	head_ts=$(git -C "$wt" log -1 --format='%ct' HEAD 2>/dev/null || echo 0)
	age=$([ "$head_ts" -gt 0 ] 2>/dev/null && echo "$(( (now - head_ts) / 86400 ))d" || echo "?")

	# Squash-merged branches are not ancestors of main, so PR state is the
	# real signal; merge-base only catches fast-forward/rebase merges.
	git merge-base --is-ancestor "$head" origin/main 2>/dev/null && merged=YES || merged=no

	# Distinguish real WIP (tracked edits) from disposable untracked scratch.
	porcelain=$(git -C "$wt" status --porcelain 2>/dev/null)
	if [ -z "$porcelain" ]; then dirty=clean
	elif printf '%s\n' "$porcelain" | grep -qv '^??'; then
		dirty="wip:$(printf '%s\n' "$porcelain" | grep -cv '^??')"
	else dirty="scratch:$(printf '%s\n' "$porcelain" | grep -c '^??')"; fi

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

	chat_activity=$(
		for source in claude codex cursor opencode; do
			case "$source" in
				claude) ts=$(latest_text_session "$claude_sessions" "$wt") ;;
				codex) ts=$(latest_text_session "$codex_sessions" "$wt") ;;
				cursor) ts=$(latest_cursor_session "$wt") ;;
				opencode) ts=$(latest_opencode_session "$wt") ;;
			esac
			[ "${ts:-0}" -gt 0 ] 2>/dev/null && printf '%s\t%s\n' "$ts" "$source"
		done | sort -t$'\t' -k1,1nr | head -1
	)
	last="-"; last_ts=0
	if [ -n "$chat_activity" ]; then
		last_ts=${chat_activity%%$'\t'*}
		source=${chat_activity#*$'\t'}
		last="$source:$(date -r "$last_ts" '+%Y-%m-%d' 2>/dev/null)"
	fi
	recent=$([ "$last_ts" -gt 0 ] 2>/dev/null && [ $(( (now - last_ts) / 86400 )) -le 4 ] && echo yes || echo no)

	case "$dirty" in wip:*) bucket=hold-wip ;; *)
		case "$pr" in *OPEN*) bucket=hold-open-pr ;; *)
			if [ "$recent" = yes ]; then bucket=verify-recent-chat
			elif [ "$merged" = YES ] || [ "$pr" != "-" ]; then bucket=safe
			else bucket=review; fi ;;
		esac ;;
	esac

	printf "%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\n" \
		"$size" "$age" "$merged" "$dirty" "$remote" "$pr" "$last" "$bucket" "$wt"
done | sort -t$'\t' -k1,1 -rh

rm -f "$prs"
