# Model routing

Seed for `docs/agents/models.md`. It maps each named workstream to an exact
model for every delegate runtime installed on this machine. Delete columns for
runtimes the machine cannot use.

## Resolution contract

1. A caller names one route from the table below. It does not choose a model by
   memory or by a generic "strong" or "fast" label.
2. A scalar route launches one delegate. A panel route launches one delegate
   per comma-separated entry. A pool route supplies candidates and launches one
   entry whose model family differs from the parent when possible.
3. `inherit-parent` and `auto` both mean to omit the model field. They are valid
   in every runtime and still count as entries in a panel.
4. A missing route or runtime cell inherits the parent. An unavailable real id
   is an error to repair with `/setup-ayvbrg-stack`, not a reason to guess.
5. An in-harness delegate reads the current runtime's cell. The Delegate
   playbook reads the target runtime's cell and passes that value to its CLI
   skill.

Codex cells use `model@effort` because its API carries those values separately.
OpenCode cells use its `provider/model#variant` syntax. Pi cells use `provider/model:<thinking>` when the route pins a thinking level; `openai-codex/gpt-5.6-sol` is the exact Pi model id for the sol family. Claude Code cells use
the aliases accepted by its agent tool. Cursor cells are complete Task model
slugs.

## The map

| Route | Shape | Claude Code | Codex | Cursor | OpenCode | Pi |
| --- | --- | --- | --- | --- | --- | --- |
| `feature, refactoring` | scalar | `sonnet` | `gpt-5.6-terra@xhigh` | `cursor-grok-4.6-xhigh-fast` | `openrouter/x-ai/grok-4.6` | `openai-codex/gpt-5.6-sol:xhigh` |
| `bug-fix` | scalar | `opus` | `gpt-5.6-sol@max` | `gpt-5.6-sol-max` | `openai/gpt-5.6-sol#high` | `openai-codex/gpt-5.6-sol:max` |
| `perf-issue` | scalar | `opus` | `gpt-5.6-sol@max` | `gpt-5.6-sol-max` | `openai/gpt-5.6-sol#high` | `openai-codex/gpt-5.6-sol:max` |
| `hillclimb` | scalar | `opus` | `gpt-5.6-sol@max` | `gpt-5.6-sol-max` | `openai/gpt-5.6-sol#high` | `openai-codex/gpt-5.6-sol:max` |
| `judgment and prose` | scalar | `fable` | `gpt-5.6-sol@max` | `claude-fable-5-thinking-max` | `anthropic/claude-fable-5` | `openai-codex/gpt-5.6-sol:max` |
| `hardest tasks` | scalar | `fable` | `gpt-5.6-sol@max` | `claude-fable-5-thinking-max` | `anthropic/claude-fable-5` | `openai-codex/gpt-5.6-sol:max` |
| `how explorer` | scalar | `sonnet` | `gpt-5.6-terra@xhigh` | `cursor-grok-4.6-xhigh-fast` | `openrouter/x-ai/grok-4.6` | `openai-codex/gpt-5.6-sol:xhigh` |
| `how explainer` | scalar | `fable` | `gpt-5.6-sol@max` | `claude-fable-5-thinking-max` | `anthropic/claude-fable-5` | `openai-codex/gpt-5.6-sol:max` |
| `how critics` | panel | `fable, opus, sonnet` | `gpt-5.6-sol@max, gpt-5.5@xhigh, gpt-5.4@xhigh` | `claude-fable-5-thinking-max, gpt-5.6-sol-max, cursor-grok-4.6-xhigh-fast, claude-opus-5-thinking-xhigh` | `anthropic/claude-fable-5, openai/gpt-5.6-sol#high, openrouter/x-ai/grok-4.6, anthropic/claude-opus-5` | `openai-codex/gpt-5.6-sol:max, openai-codex/gpt-5.6-sol:xhigh, openai-codex/gpt-5.6-sol:high` |
| `why investigators` | scalar | `sonnet` | `gpt-5.6-terra@xhigh` | `cursor-grok-4.6-xhigh-fast` | `openrouter/x-ai/grok-4.6` | `openai-codex/gpt-5.6-sol:xhigh` |
| `why synthesizer` | scalar | `fable` | `gpt-5.6-sol@max` | `claude-fable-5-thinking-max` | `anthropic/claude-fable-5` | `openai-codex/gpt-5.6-sol:max` |
| `reflect tooling` | scalar | `opus` | `gpt-5.6-sol@max` | `gpt-5.6-sol-max` | `openai/gpt-5.6-sol#high` | `openai-codex/gpt-5.6-sol:max` |
| `reflect judgment, divergent, synthesizer` | scalar | `fable` | `gpt-5.6-sol@max` | `claude-fable-5-thinking-max` | `anthropic/claude-fable-5` | `openai-codex/gpt-5.6-sol:max` |
| `arena runners` | panel | `fable, opus, sonnet` | `gpt-5.6-sol@max, gpt-5.5@xhigh, gpt-5.4@xhigh` | `claude-fable-5-thinking-max, gpt-5.6-sol-max, cursor-grok-4.6-xhigh-fast, claude-opus-5-thinking-xhigh` | `anthropic/claude-fable-5, openai/gpt-5.6-sol#high, openrouter/x-ai/grok-4.6, anthropic/claude-opus-5` | `openai-codex/gpt-5.6-sol:max, openai-codex/gpt-5.6-sol:xhigh, openai-codex/gpt-5.6-sol:high` |
| `arena cross-judge pool` | pool | `fable, opus, sonnet` | `gpt-5.6-sol@max, gpt-5.5@xhigh, gpt-5.4@xhigh` | `claude-fable-5-thinking-max, gpt-5.6-sol-max, cursor-grok-4.6-xhigh-fast, claude-opus-5-thinking-xhigh` | `anthropic/claude-fable-5, openai/gpt-5.6-sol#high, openrouter/x-ai/grok-4.6, anthropic/claude-opus-5` | `openai-codex/gpt-5.6-sol:max, openai-codex/gpt-5.6-sol:xhigh, openai-codex/gpt-5.6-sol:high` |
| `swarm workers` | scalar | `sonnet` | `gpt-5.6-luna@high` | `cursor-grok-4.6-xhigh-fast` | `openrouter/x-ai/grok-4.6` | `openai-codex/gpt-5.6-sol:high` |
| `architect runners` | panel | `fable, opus, sonnet` | `gpt-5.6-sol@max, gpt-5.5@xhigh, gpt-5.4@xhigh` | `claude-fable-5-thinking-max, gpt-5.6-sol-max, cursor-grok-4.6-xhigh-fast, claude-opus-5-thinking-xhigh` | `anthropic/claude-fable-5, openai/gpt-5.6-sol#high, openrouter/x-ai/grok-4.6, anthropic/claude-opus-5` | `openai-codex/gpt-5.6-sol:max, openai-codex/gpt-5.6-sol:xhigh, openai-codex/gpt-5.6-sol:high` |
| `interrogate reviewers` | panel | `fable, opus, sonnet` | `gpt-5.6-sol@max, gpt-5.5@xhigh, gpt-5.4@xhigh` | `claude-fable-5-thinking-max, gpt-5.6-sol-max, cursor-grok-4.6-xhigh-fast, claude-opus-5-thinking-xhigh` | `anthropic/claude-fable-5, openai/gpt-5.6-sol#high, openrouter/x-ai/grok-4.6, anthropic/claude-opus-5` | `openai-codex/gpt-5.6-sol:max, openai-codex/gpt-5.6-sol:xhigh, openai-codex/gpt-5.6-sol:high` |

The route names and shapes are fixed. Model values are local configuration.
`/setup-ayvbrg-stack` preserves an existing valid value, replaces retired ids
from the current catalog, and refreshes the date above.
