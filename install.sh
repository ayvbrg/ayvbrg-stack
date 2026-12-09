#!/usr/bin/env bash
set -euo pipefail

readonly ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
readonly AGENTS_GLOBAL_STATE="$HOME/.local/state/dotfiles/AGENTS.md"
readonly HOOKS="$ROOT/hooks"
readonly HOOK_TOOL="$ROOT/tools/ayvbrg-hooks"
readonly TOOLS="$ROOT/tools/ayvbrg-tools"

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

It also installs tools/ayvbrg-hooks and tools/ayvbrg-tools with \`uv tool install --editable\`
and runs \`ayvbrg-hook wire\`, which adds the ayvbrg hooks to Claude Code, Codex,
Antigravity, and Grok next to any hooks already there. Pi loads the linked
extension in ~/.pi/agent/extensions. hooks/rules.toml is linked to
~/.config/agents/rules.toml, the hook's rules for every project.

Cursor and Grok Build read skills from ~/.cursor/skills, one symlink per
skill, so other skills already in that directory stay. Grok also reads
~/.grok/skills, which is one symlink to this checkout. The Claude Code agent
files are linked into ~/.cursor/agents.

Retired Cursor rule files, the ci-watcher role, and the old global AGENTS.md
copy are removed when they still point into this checkout or at that copy.
EOF
}

agent_skill_copies() {
  cat <<EOF
$ROOT/agents/codex/ayvbrg-agent.toml|$HOME/.codex/agents/ayvbrg-agent.toml
$ROOT/agents/codex/comment-sicko.toml|$HOME/.codex/agents/comment-sicko.toml
EOF
}

cursor_skill_links() {
  local dest="$HOME/.cursor/skills" skill
  if [[ -L "$dest" && "$(current_link "$dest")" == "$ROOT/skills" ]]; then
    printf '%s|%s\n' "$ROOT/skills" "$dest"
    return
  fi
  [[ -L "$dest" ]] && fail "$dest is a symlink to $(current_link "$dest"), not $ROOT/skills"
  for skill in "$ROOT"/skills/*/SKILL.md; do
    [[ -f "$skill" ]] || continue
    skill="$(dirname "$skill")"
    printf '%s|%s\n' "$skill" "$dest/$(basename "$skill")"
  done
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
$ROOT/skills|$HOME/.grok/skills
$ROOT/agents/claude-code/ayvbrg-agent.md|$HOME/.cursor/agents/ayvbrg-agent.md
$ROOT/agents/claude-code/comment-sicko.md|$HOME/.cursor/agents/comment-sicko.md
$HOOKS/pi/ayvbrg-hooks.ts|$HOME/.pi/agent/extensions/ayvbrg-hooks.ts
EOF
  cursor_skill_links
}

legacy_agent_links() {
  cat <<EOF
$HOME/.agents/AGENTS.md
$HOME/.codex/AGENTS.md
$HOME/.claude/CLAUDE.md
$HOME/.gemini/config/AGENTS.md
$HOME/.pi/agent/AGENTS.md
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
  [[ -f "$HOOK_TOOL/pyproject.toml" ]] || fail "ayvbrg-hooks is missing at $HOOK_TOOL"
  [[ -f "$TOOLS/pyproject.toml" ]] || fail "ayvbrg-tools is missing at $TOOLS"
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

remove_stale_cursor_skills() {
  local dest="$HOME/.cursor/skills" target name
  [[ -d "$dest" && ! -L "$dest" ]] || return 0
  for target in "$dest"/*; do
    [[ -L "$target" ]] || continue
    name="$(basename "$target")"
    [[ "$(current_link "$target")" == "$ROOT/skills/$name" ]] || continue
    [[ -f "$ROOT/skills/$name/SKILL.md" ]] || rm -f "$target"
  done
}

remove_legacy_agents() {
  local target
  while IFS= read -r target; do
    [[ -n "$target" ]] || continue
    if is_owned_legacy_link "$target"; then rm -f "$target"; fi
  done < <(legacy_agent_links)
  if [[ -f "$AGENTS_GLOBAL_STATE" && ! -L "$AGENTS_GLOBAL_STATE" ]]; then rm -- "$AGENTS_GLOBAL_STATE"; fi
}

hook_bin() {
  printf '%s/ayvbrg-hook' "$(uv tool dir --bin)"
}

install_tools() {
  command -v uv >/dev/null || fail "uv is required to install ayvbrg-hooks and ayvbrg-tools"
  stage "Install ayvbrg-hooks and ayvbrg-tools, and wire runner hooks"
  uv tool install --quiet --force --editable "$HOOK_TOOL[slop]"
  uv tool install --quiet --force --editable "$TOOLS"
  "$(hook_bin)" wire
  success "ayvbrg-hook runs from $HOOK_TOOL for Claude Code, Codex, Antigravity, Pi, and Grok."
}

inspect_tools() {
  local name dir stale=0
  command -v uv >/dev/null || { printf '%b  %s\n' "${RED}missing${RESET}" "uv"; return 1; }
  for name in ayvbrg-hooks ayvbrg-tools; do
    dir=$HOOK_TOOL; [[ $name == ayvbrg-tools ]] && dir=$TOOLS
    if ! grep -qF "editable = \"$dir\"" "$(uv tool dir)/$name/uv-receipt.toml" 2>/dev/null; then
      printf '%b  %s (not an editable install of %s)\n' "${YELLOW}stale${RESET}" "$name" "$dir"
      stale=1
    fi
  done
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
  remove_stale_cursor_skills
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
  if [[ -d "$HOME/.cursor/skills" && ! -L "$HOME/.cursor/skills" ]]; then
    local name
    for target in "$HOME/.cursor/skills"/*; do
      [[ -L "$target" ]] || continue
      name="$(basename "$target")"
      [[ "$(current_link "$target")" == "$ROOT/skills/$name" ]] || continue
      [[ -f "$ROOT/skills/$name/SKILL.md" ]] && continue
      printf '%b  %s (skill removed from this checkout)\n' "${YELLOW}stale${RESET}" "$target"
      drift=1
    done
  fi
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
