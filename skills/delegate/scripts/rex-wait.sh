#!/usr/bin/env bash
# Usage: rex-wait.sh <session> <block> [startup-seconds]
# Exit: 0 done or idle, 2 blocked, 3 error, 4 pane closed or program exited,
#       5 no status reported within startup-seconds (default 180).
set -uo pipefail

if [ "$#" -lt 2 ] || [ "$#" -gt 3 ]; then
	printf 'usage: rex-wait.sh <session> <block> [startup-seconds]\n' >&2
	exit 64
fi

session="$1"
block="$2"
startup="${3:-180}"
rex="$(command -v rex || printf '%s/rex' "${REX_BIN_DIR:-}")"
[ -x "$rex" ] || { printf 'rex-wait: rex is not on PATH and REX_BIN_DIR is unset\n' >&2; exit 64; }

started=$SECONDS
seen_working=0
while :; do
	if ! status="$("$rex" block call -s "$session" -b "$block" program_status 2>/dev/null)"; then
		printf '{"state":"closed"}\n'
		exit 4
	fi
	record="$(jq -c '[.records[] | select(.id == null)][0] // empty' <<<"$status")"
	state="$(jq -r '.state // empty' <<<"${record:-null}")"

	case "$state" in
	working) seen_working=1 ;;
	done) printf '%s\n' "$record"; exit 0 ;;
	idle) [ "$seen_working" = 1 ] && { printf '%s\n' "$record"; exit 0; } ;;
	blocked) printf '%s\n' "$record"; exit 2 ;;
	error) printf '%s\n' "$record"; exit 3 ;;
	esac

	if "$rex" block call -s "$session" -b "$block" process 2>/dev/null |
		jq -e '.last_exit != null' >/dev/null; then
		printf '{"state":"exited"}\n'
		exit 4
	fi
	if [ -z "$state" ] && [ $((SECONDS - started)) -ge "$startup" ]; then
		printf '{"state":"silent"}\n'
		exit 5
	fi
	sleep 3
done
