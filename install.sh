#!/usr/bin/env bash
set -euo pipefail

readonly ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
readonly AGENTS_GLOBAL_STATE="$HOME/.local/state/dotfiles/AGENTS.md"

if [[ -t 1 ]]; then
  readonly BOLD=$'\033[1m' BLUE=$'\033[34m' CYAN=$'\033[36m'
  readonly GREEN=$'\033[32m' YELLOW=$'\033[33m' RED=$'\033[31m' RESET=$'\033[0m'
else
  readonly BOLD="" BLUE="" CYAN="" GREEN="" YELLOW="" RED="" RESET=""
fi

stage() { printf '\n%s==>%s %s%s%s\n' "$BLUE" "$RESET" "$BOLD" "$*" "$RESET"; }
success() { printf '%s✓%s %s\n' "$GREEN" "$RESET" "$*"; }
note() { printf '%s•%s %s\n' "$CYAN" "$RESET" "$*"; }
fail() { printf '%serror:%s %s\n' "$RED" "$RESET" "$*" >&2; exit 1; }

usage() {
  cat <<EOF
Usage:
  ./link-agent-skills.sh         Link agent skills from this checkout.
  ./link-agent-skills.sh check   Inspect those links.

The checkout must already exist. Pull, then run this script. It does not
install Nix, packages, or the rest of the Mac configuration.

AGENTS.md is copied to $AGENTS_GLOBAL_STATE and Codex, Claude Code, Pi, and
Antigravity link to that copy, matching bootstrap.sh and Home Manager. Codex agent roles are
copied (not symlinked) because Codex rejects symlinks for those files. Rerun
after editing AGENTS.md or a Codex role. Invoke \$ayvbrg-mode in Codex or
/ayvbrg-mode in Claude Code when needed.

Paths left behind by the retired Cursor integration are removed when they
still point into this checkout.
EOF
}

agent_skill_copies() {
  cat <<EOF
$ROOT/config/agents/AGENTS.md|$AGENTS_GLOBAL_STATE
$ROOT/config/agents/agents/codex/ayvbrg-agent.toml|$HOME/.codex/agents/ayvbrg-agent.toml
$ROOT/config/agents/agents/codex/ci-watcher.toml|$HOME/.codex/agents/ci-watcher.toml
$ROOT/config/agents/agents/codex/comment-sicko.toml|$HOME/.codex/agents/comment-sicko.toml
EOF
}

agent_skill_links() {
  cat <<EOF
$AGENTS_GLOBAL_STATE|$HOME/.agents/AGENTS.md
$ROOT/config/agents/rules|$HOME/.agents/rules
$ROOT/config/agents/skills|$HOME/.agents/skills
$AGENTS_GLOBAL_STATE|$HOME/.codex/AGENTS.md
$AGENTS_GLOBAL_STATE|$HOME/.claude/CLAUDE.md
$ROOT/config/agents/skills|$HOME/.claude/skills
$ROOT/config/agents/agents/claude-code/ayvbrg-agent.md|$HOME/.claude/agents/ayvbrg-agent.md
$ROOT/config/agents/agents/claude-code/ci-watcher.md|$HOME/.claude/agents/ci-watcher.md
$ROOT/config/agents/agents/claude-code/comment-sicko.md|$HOME/.claude/agents/comment-sicko.md
$AGENTS_GLOBAL_STATE|$HOME/.gemini/config/AGENTS.md
$ROOT/config/agents/skills|$HOME/.gemini/config/skills
$AGENTS_GLOBAL_STATE|$HOME/.pi/agent/AGENTS.md
$ROOT/config/pi/agent/models.json|$HOME/.pi/agent/models.json
$ROOT/config/pi/agent/settings.json|$HOME/.pi/agent/settings.json
$ROOT/config/pi/agent/extensions/service-tier.ts|$HOME/.pi/agent/extensions/service-tier.ts
EOF
}

legacy_agent_links() {
  cat <<EOF
$HOME/.cursor/rules/agents.mdc
$HOME/.cursor/rules/connectors.mdc
$HOME/.cursor/rules/communication.mdc
$HOME/.cursor/rules/github.mdc
$HOME/.cursor/rules/genmedia.mdc
$HOME/.cursor/rules/python.mdc
$HOME/.cursor/rules/research.mdc
$HOME/.cursor/rules/authorization.mdc
$HOME/.cursor/agents/ayvbrg-agent.md
$HOME/.cursor/agents/ci-watcher.md
$HOME/.cursor/agents/comment-sicko.md
EOF
}

require_checkout() {
  local agent
  [[ -e "$ROOT/.git" ]] || fail "run this from a git checkout of the dotfiles"
  [[ -d "$ROOT/config/agents/skills" ]] || fail "agent skills are missing at $ROOT/config/agents/skills"
  [[ -f "$ROOT/config/agents/AGENTS.md" ]] || fail "global agent instructions are missing"
  [[ -d "$ROOT/config/agents/agents/codex" ]] || fail "codex agents are missing at $ROOT/config/agents/agents/codex"
  for agent in ayvbrg-agent ci-watcher comment-sicko; do
    [[ -f "$ROOT/config/agents/agents/claude-code/$agent.md" ]] || fail "claude agent is missing: $agent"
  done
}

current_link() {
  readlink "$1" 2>/dev/null || true
}

copy_path() {
  local source="$1" target="$2"
  [[ -f "$source" ]] || fail "missing source: $source"
  [[ -L "$target" ]] && fail "refusing to replace symlink with a copy: $target"
  mkdir -p "$(dirname "$target")"
  cp "$source" "$target"
}

link_path() {
  local source="$1" target="$2"
  [[ -e "$source" || -L "$source" ]] || fail "missing source: $source"
  mkdir -p "$(dirname "$target")"
  if [[ -L "$target" ]]; then
    if [[ "$(current_link "$target")" == "$source" ]]; then
      return
    fi
    rm -f "$target"
  elif [[ -e "$target" ]]; then
    fail "refusing to replace non-symlink: $target"
  fi
  ln -s "$source" "$target"
}

is_owned_legacy_link() {
  local target="$1" link
  [[ -L "$target" ]] || return 1
  link="$(current_link "$target")"
  [[ "$link" == "$ROOT"/* || "$link" == "$AGENTS_GLOBAL_STATE" ]]
}

remove_legacy_agents() {
  local target
  while IFS= read -r target; do
    [[ -n "$target" ]] || continue
    if is_owned_legacy_link "$target"; then rm -f "$target"; fi
  done < <(legacy_agent_links)
}

apply_links() {
  local source target
  require_checkout
  stage "Link agent skills"
  note "Sources are in $ROOT. Nix is not used."
  while IFS='|' read -r source target; do
    copy_path "$source" "$target"
  done < <(agent_skill_copies)
  while IFS='|' read -r source target; do
    link_path "$source" "$target"
  done < <(agent_skill_links)
  remove_legacy_agents
  success "Agent skills are linked from this checkout."
}

inspect_links() {
  local source target status drift=0
  require_checkout
  stage "Inspect agent skill links"
  while IFS='|' read -r source target; do
    if [[ -f "$target" && ! -L "$target" ]] && cmp -s "$source" "$target"; then
      status="${GREEN}copied${RESET}"
    elif [[ -e "$target" || -L "$target" ]]; then
      status="${YELLOW}stale${RESET}"
      drift=1
    else
      status="${RED}missing${RESET}"
      drift=1
    fi
    printf '%b  %s\n' "$status" "$target"
  done < <(agent_skill_copies)
  while IFS='|' read -r source target; do
    if [[ -L "$target" && "$(current_link "$target")" == "$source" ]]; then
      status="${GREEN}linked${RESET}"
    elif [[ -e "$target" || -L "$target" ]]; then
      status="${YELLOW}existing${RESET}"
      drift=1
    else
      status="${RED}missing${RESET}"
      drift=1
    fi
    printf '%b  %s\n' "$status" "$target"
  done < <(agent_skill_links)
  while IFS= read -r target; do
    [[ -n "$target" ]] || continue
    if is_owned_legacy_link "$target"; then
      printf '%b  %s (retired link, should be removed)\n' "${YELLOW}legacy${RESET}" "$target"
      drift=1
    fi
  done < <(legacy_agent_links)
  ((drift == 0)) || fail "one or more agent skill links differ from this checkout"
  success "Every agent skill link matches this checkout."
}

main() {
  case "${1:-}" in
    "" | apply | --apply) apply_links ;;
    check | --check) inspect_links ;;
    -h | --help | help) usage ;;
    *) usage >&2; exit 2 ;;
  esac
}

main "$@"
