#!/usr/bin/env bash
set -euo pipefail

readonly ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
readonly AGENTS_GLOBAL_STATE="$HOME/.local/state/dotfiles/AGENTS.md"
readonly HOOKS="$ROOT/hooks"
readonly TOOLS="$ROOT/tools"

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
  ./install.sh         Link agent skills from this checkout.
  ./install.sh check   Inspect those links.

The checkout must already exist. Pull, then run this script.

Codex agent roles are
copied (not symlinked) because Codex rejects symlinks for those files. Rerun
after editing a Codex role. Invoke \$ayvbrg-mode in Codex or
/ayvbrg-mode in Claude Code when needed.

It also installs each tool under tools/ with \`uv tool install --editable\` and runs
\`ayvbrg-hook wire\`, which adds the ayvbrg hooks to Claude Code, Codex,
Antigravity, and Grok next to any hooks already there. hooks/rules.toml is
linked to ~/.config/agents/rules.toml, the hook's rules for every project.

Grok Build reads skills from ~/.claude/skills and ~/.agents/skills, and hooks
from ~/.cursor/hooks.json. The Claude Code agent files are linked into
~/.cursor/agents.

Retired Cursor rule files, the ci-watcher role, the Pi extension, and the old
global AGENTS.md copy are removed when they still point into this checkout or at
that copy. The retired ayvbrg-tools package is uninstalled.
EOF
}

agent_skill_copies() {
  cat <<EOF
$ROOT/agents/codex/ayvbrg-agent.toml|$HOME/.codex/agents/ayvbrg-agent.toml
$ROOT/agents/codex/comment-sicko.toml|$HOME/.codex/agents/comment-sicko.toml
EOF
}

agent_skill_links() {
  cat <<EOF
$ROOT/rules|$HOME/.agents/rules
$HOOKS/rules.toml|${XDG_CONFIG_HOME:-$HOME/.config}/agents/rules.toml
$ROOT/skills|$HOME/.agents/skills
$ROOT/skills|$HOME/.claude/skills
$ROOT/agents/claude-code/ayvbrg-agent.md|$HOME/.claude/agents/ayvbrg-agent.md
$ROOT/agents/claude-code/comment-sicko.md|$HOME/.claude/agents/comment-sicko.md
$ROOT/skills|$HOME/.gemini/config/skills
$ROOT/agents/claude-code/ayvbrg-agent.md|$HOME/.cursor/agents/ayvbrg-agent.md
$ROOT/agents/claude-code/comment-sicko.md|$HOME/.cursor/agents/comment-sicko.md
EOF
}

legacy_agent_links() {
  cat <<EOF
$HOME/.agents/AGENTS.md
$HOME/.codex/AGENTS.md
$HOME/.claude/CLAUDE.md
$HOME/.gemini/config/AGENTS.md
$HOME/.pi/agent/AGENTS.md
$HOME/.pi/agent/extensions/ayvbrg-hooks.ts
$HOME/.cursor/rules/agents.mdc
$HOME/.cursor/rules/connectors.mdc
$HOME/.cursor/rules/communication.mdc
$HOME/.cursor/rules/github.mdc
$HOME/.cursor/rules/genmedia.mdc
$HOME/.cursor/rules/python.mdc
$HOME/.cursor/rules/research.mdc
$HOME/.cursor/rules/authorization.mdc
$HOME/.cursor/agents/ci-watcher.md
$HOME/.claude/agents/ci-watcher.md
EOF
}

require_checkout() {
  local agent
  [[ -e "$ROOT/.git" ]] || fail "run this from a git checkout of ayvbrg-stack"
  [[ -d "$ROOT/skills" ]] || fail "agent skills are missing at $ROOT/skills"
  [[ -d "$ROOT/agents/codex" ]] || fail "codex agents are missing at $ROOT/agents/codex"
  [[ -f "$TOOLS/hooks/pyproject.toml" ]] || fail "the hook tool is missing at $TOOLS/hooks"
  for agent in ayvbrg-agent comment-sicko; do
    [[ -f "$ROOT/agents/claude-code/$agent.md" ]] || fail "claude agent is missing: $agent"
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
  if [[ -f "$AGENTS_GLOBAL_STATE" && ! -L "$AGENTS_GLOBAL_STATE" ]]; then rm -- "$AGENTS_GLOBAL_STATE"; fi
}

tool_dirs() {
  local project
  for project in "$TOOLS"/*/pyproject.toml; do dirname "$project"; done
}

hook_bin() {
  printf '%s/ayvbrg-hook' "$(uv tool dir --bin)"
}

install_tools() {
  local dir extra
  command -v uv >/dev/null || fail "uv is required to install the tools in $TOOLS"
  stage "Install the tools and wire runner hooks"
  # Uninstalling the old bundle deletes its commands by name, so it goes before the tools that replace them.
  if [[ -d "$(uv tool dir)/ayvbrg-tools" ]]; then uv tool uninstall --quiet ayvbrg-tools; fi
  while IFS= read -r dir; do
    extra=""; [[ $dir == "$TOOLS/hooks" ]] && extra="[slop]"
    uv tool install --quiet --force --editable "$dir$extra"
  done < <(tool_dirs)
  "$(hook_bin)" wire
  success "The tools run from $TOOLS, and Claude Code, Codex, Antigravity, and Grok call ayvbrg-hook."
}

inspect_tools() {
  local name dir stale=0
  command -v uv >/dev/null || { printf '%b  %s\n' "${RED}missing${RESET}" "uv"; return 1; }
  while IFS= read -r dir; do
    name="$(sed -n 's/^name = "\(.*\)"$/\1/p' "$dir/pyproject.toml")"
    if ! grep -qF "editable = \"$dir\"" "$(uv tool dir)/$name/uv-receipt.toml" 2>/dev/null; then
      printf '%b  %s (not an editable install of %s)\n' "${YELLOW}stale${RESET}" "$name" "$dir"
      stale=1
    fi
  done < <(tool_dirs)
  if [[ -d "$(uv tool dir)/ayvbrg-tools" ]]; then
    printf '%b  ayvbrg-tools (retired package, should be uninstalled)\n' "${YELLOW}legacy${RESET}"
    stale=1
  fi
  [[ $stale == 0 ]] || return 1
  "$(hook_bin)" wire --check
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
  install_tools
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
  inspect_tools || drift=1
  ((drift == 0)) || fail "one or more agent skill links or hooks differ from this checkout"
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
