---
description: Named skill-role model and CLI routes
alwaysApply: true
---

# Model routes

Resolve every named skill role through this file before dispatching it. A role
names one route or a comma-separated route list. A list dispatches one agent per
entry unless the skill names it as a pool and chooses one entry.

A named route tells the caller which skill to invoke and which model parameters
to pass. The caller owns route resolution, fallback, access, prompts, output
paths, and concurrency. Delegate skills only execute the supplied parameters.

A missing role, route, or route parameter stops the dispatch. When a delegate
reports that its CLI, SDK, authentication, or model is unavailable before work
starts, the caller falls back to `inherit-parent`: dispatch an `ayvbrg-agent`
subagent inside the current harness with the parent model and reasoning effort,
without a model override. In a route list, replace only the unavailable entry so
the fan-out count stays unchanged. Once a delegate starts, surface its failure
instead of starting a second agent. Role assignments never default to
`inherit-parent`.

## Routes

For a named route, call the Skill tool with the skill in its row and pass the
exact listed parameters.

| Route            | Skill             | Model                       | Effort   | Fast   |
| ---------------- | ----------------- | --------------------------- | -------- | ------ |
| `codex-sol-high` | `codex-cli`       | `gpt-5.6-sol`               | `high`   | —      |
| `codex-sol`      | `codex-cli`       | `gpt-5.6-sol`               | `medium` | —      |
| `cursor-grok`    | `cursor-sdk`      | `grok-4.6`                  | `xhigh`  | `true` |
| `claude-fable`   | `claude-code-cli` | `fable`                     | —        | —      |
| `claude-opus`    | `claude-code-cli` | `opus`                      | —        | —      |
| `opencode-kimi`  | `opencode-cli`    | `opencode-go/kimi-k3`       | `max`    | —      |
| `opencode-glm`   | `opencode-cli`    | `opencode-go/glm-5.3-flash` | `high`   | —      |

## Roles

| Role                       | Route or route list                                             |
| -------------------------- | --------------------------------------------------------------- |
| feature                    | `codex-sol-high`                                                |
| refactoring                | `codex-sol-high`                                                |
| bug-fix                    | `codex-sol-high`                                                |
| perf-issue                 | `codex-sol-high`                                                |
| hillclimb                  | `codex-sol-high`                                                |
| judgment and prose         | `claude-fable`                                                  |
| hardest tasks              | `codex-sol-high`                                                |
| how explorer               | `opencode-glm`                                                  |
| how explainer              | `claude-fable`                                                  |
| how critics                | `codex-sol-high`, `cursor-grok`, `claude-opus`, `opencode-kimi` |
| why investigators          | `codex-sol-high`                                                |
| why synthesizer            | `codex-sol-high`                                                |
| recall miners              | `opencode-glm`                                                  |
| show-me-your-work reviewer | `cursor-grok`                                                   |
| reflect tooling            | `codex-sol-high`                                                |
| reflect judgment           | `claude-fable`                                                  |
| reflect divergent          | `claude-fable`                                                  |
| reflect synthesizer        | `codex-sol-high`                                                |
| arena runners              | `codex-sol-high`, `cursor-grok`, `claude-fable`, `opencode-glm` |
| arena cross-judge pool     | `codex-sol-high`, `cursor-grok`, `claude-opus`, `opencode-kimi` |
| swarm workers              | `opencode-glm`                                                  |
| architect runners          | `codex-sol-high`, `cursor-grok`, `claude-opus`, `opencode-glm`  |
| interrogate reviewers      | `codex-sol-high`, `cursor-grok`, `claude-opus`, `opencode-kimi` |
