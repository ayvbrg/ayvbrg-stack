#!/usr/bin/env bash

set -euo pipefail

repo_root="${1:-$(git rev-parse --show-toplevel)}"
live_check="${2:-}"
models="$repo_root/config/agents/skills/setup-ayvbrg-stack/models.md"
failures=0

routes=(
  'feature, refactoring|config/agents/skills/ayvbrg-mode/playbooks/feature.md'
  'feature, refactoring|config/agents/skills/ayvbrg-mode/playbooks/refactor.md'
  'feature, refactoring|config/agents/skills/dispatching-parallel-agents/SKILL.md'
  'feature, refactoring|config/agents/skills/work-until-done/SKILL.md'
  'bug-fix|config/agents/skills/ayvbrg-mode/playbooks/bug-fix.md'
  'bug-fix|config/agents/skills/work-until-done/SKILL.md'
  'perf-issue|config/agents/skills/ayvbrg-mode/playbooks/bug-fix.md'
  'hillclimb|config/agents/skills/ayvbrg-mode/playbooks/bug-fix.md'
  'hillclimb|config/agents/skills/dispatching-parallel-agents/SKILL.md'
  'judgment and prose|config/agents/skills/dispatching-parallel-agents/SKILL.md'
  'judgment and prose|config/agents/skills/work-until-done/SKILL.md'
  'hardest tasks|config/agents/skills/dispatching-parallel-agents/SKILL.md'
  'how explorer|config/agents/skills/how/SKILL.md'
  'how explorer|config/agents/skills/work-until-done/SKILL.md'
  'how explainer|config/agents/skills/how/SKILL.md'
  'how critics|config/agents/skills/how/SKILL.md'
  'why investigators|config/agents/skills/why/SKILL.md'
  'why synthesizer|config/agents/skills/why/SKILL.md'
  'reflect tooling|config/agents/skills/reflect/SKILL.md'
  'reflect judgment, divergent, synthesizer|config/agents/skills/reflect/SKILL.md'
  'arena runners|config/agents/skills/arena/SKILL.md'
  'arena cross-judge pool|config/agents/skills/arena/SKILL.md'
  'swarm workers|config/agents/skills/swarm/SKILL.md'
  'architect runners|config/agents/skills/architect/SKILL.md'
  'interrogate reviewers|config/agents/skills/interrogate/SKILL.md'
  'interrogate reviewers|config/agents/skills/work-until-done/SKILL.md'
)

for route_and_consumer in "${routes[@]}"; do
  route="${route_and_consumer%%|*}"
  consumer="${route_and_consumer#*|}"
  if ! rg -Fq "| \`$route\` |" "$models"; then
    printf 'missing model route: %s\n' "$route" >&2
    failures=$((failures + 1))
  fi
  if ! rg -Fq "\`$route\`" "$repo_root/$consumer"; then
    printf 'route %s is not wired in %s\n' "$route" "$consumer" >&2
    failures=$((failures + 1))
  fi
done

route_count="$(rg -c '^\| `[^`]+` \| (scalar|panel|pool) \|' "$models")"
if [[ "$route_count" -ne 18 ]]; then
  printf 'expected 18 model routes, found %s\n' "$route_count" >&2
  failures=$((failures + 1))
fi

if [[ "$failures" -ne 0 ]]; then
  exit 1
fi

printf 'Model routing verified: %s routes and %s consumer bindings.\n' "$route_count" "${#routes[@]}"

if [[ "$live_check" != "--live" ]]; then
  exit 0
fi

for command_name in claude codex cursor-agent jq opencode2 rg; do
  command -v "$command_name" >/dev/null 2>&1 || {
    printf 'live model check requires %s\n' "$command_name" >&2
    exit 1
  }
done

cursor_catalog="$(cursor-agent --list-models | sed 's/ - .*//')"
codex_catalog="$(codex debug models | jq -r '.models[] | .slug as $slug | .supported_reasoning_levels[].effort | "\($slug)@\(.)"')"
opencode_catalog="$(opencode2 models)"
claude_catalog=$'fable\nopus\nsonnet\nhaiku'

while IFS=$'\t' read -r route claude_value codex_value cursor_value opencode_value; do
  route="$(printf '%s' "$route" | tr -d '\140')"
  IFS=',' read -r -a claude_entries <<< "$claude_value"
  IFS=',' read -r -a codex_entries <<< "$codex_value"
  IFS=',' read -r -a cursor_entries <<< "$cursor_value"
  IFS=',' read -r -a opencode_entries <<< "$opencode_value"

  for value in "${claude_entries[@]}"; do
    value="$(printf '%s' "$value" | tr -d '\140 ')"
    [[ -z "$value" || "$value" == auto || "$value" == inherit-parent ]] && continue
    rg -Fxq "$value" <<< "$claude_catalog" || {
      printf 'Claude Code model is unavailable: %s (%s)\n' "$value" "$route" >&2
      failures=$((failures + 1))
    }
  done
  for value in "${codex_entries[@]}"; do
    value="$(printf '%s' "$value" | tr -d '\140 ')"
    [[ -z "$value" || "$value" == auto || "$value" == inherit-parent ]] && continue
    rg -Fxq "$value" <<< "$codex_catalog" || {
      printf 'Codex model is unavailable: %s (%s)\n' "$value" "$route" >&2
      failures=$((failures + 1))
    }
  done
  for value in "${cursor_entries[@]}"; do
    value="$(printf '%s' "$value" | tr -d '\140 ')"
    [[ -z "$value" || "$value" == auto || "$value" == inherit-parent ]] && continue
    rg -Fxq "$value" <<< "$cursor_catalog" || {
      printf 'Cursor model is unavailable: %s (%s)\n' "$value" "$route" >&2
      failures=$((failures + 1))
    }
  done
  for value in "${opencode_entries[@]}"; do
    value="$(printf '%s' "$value" | tr -d '\140 ')"
    value="${value%%#*}"
    [[ -z "$value" || "$value" == auto || "$value" == inherit-parent ]] && continue
    rg -Fxq "$value" <<< "$opencode_catalog" || {
      printf 'OpenCode model is unavailable: %s (%s)\n' "$value" "$route" >&2
      failures=$((failures + 1))
    }
  done
done < <(awk -F'|' '$3 ~ /(scalar|panel|pool)/ {print $2 "\t" $4 "\t" $5 "\t" $6 "\t" $7}' "$models")

if [[ "$failures" -ne 0 ]]; then
  exit 1
fi

printf 'Live catalogs resolve every seeded model.\n'
