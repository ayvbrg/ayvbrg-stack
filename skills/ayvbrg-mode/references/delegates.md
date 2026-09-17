# Delegate roles

Use these roles unless the caller supplies a delegate specification. Each role supplies its model and runner. Dispatch leaf roles through the [delegate skill](../../delegate/SKILL.md); Plan dispatcher uses its session launch procedure below. Honor an explicit effort in the role; otherwise the parent selects it according to [Codex subagents](../../delegate/SKILL.md#codex-subagents). The delegate skill owns native subagent spawning and external fallback.

| Role               | Model                             | Parameters                  | Runner      |
| ------------------ | --------------------------------- | --------------------------- | ----------- |
| Heavy reasoning    | `gpt-6-astra`                     | effort `high`               | Codex       |
| Plan dispatcher    | `gpt-6-astra`                     | effort `medium`             | Codex session |
| Implementer        | `gpt-5.6-sol`                     | effort `medium`             | Codex       |
| Cheap explorer     | `opencode-go/deepseek-v4.1-flash` | effort `high`               | Codex       |
| Fast miner         | `opencode-go/deepseek-v4.1-flash` | effort `high`               | Codex       |
| Prose and judgment | `claude-fable-5-1`                | effort `high`               | Claude Agent SDK |
| Refactoring Model  | `grok-4.6`                        | effort `xhigh`, fast `true` | Cursor SDK  |
| Feature Model      | `gpt-5.6-sol`                     | effort `medium`             | Codex       |
| How explorer       | `opencode-go/deepseek-v4.1-flash` | effort `high`               | Codex       |
| How explainer      | `gpt-6-astra`                     | effort `medium`             | Codex       |
| Reflect Tooling    | `gpt-5.6-sol`                     | effort `medium`             | Codex       |
| Why Investigators  | `grok-4.6`                        | effort `high`, fast `true`  | Cursor SDK  |
| Why Synthesizer    | `gpt-6-astra`                     | effort `medium`             | Codex       |
| Bug fix Model      | `grok-4.6`                        | effort `xhigh`, fast `true` | Cursor SDK  |

Fast miner is for bulk reads where volume beats judgment: transcript mining, log sweeps, and one-pass summaries of many files. Code exploration stays on Cheap explorer.

Plan dispatcher is a separate worker session, launched through [Plan-dispatch](../../plan-dispatch/references/launch.md), not a Delegate leaf. Its leaf agents use the remaining registry rows and Delegate normally.

## Diversity panel

Dispatch every requested row together. The default models provide different family perspectives.

| Row | Model              | Parameters                  | Runner      |
| --- | ------------------ | --------------------------- | ----------- |
| A   | `gpt-6-astra`      | effort `medium`             | Codex       |
| B   | `grok-4.6`         | effort `xhigh`, fast `true` | Cursor SDK  |
| C   | `claude-fable-5-1` | effort `medium`             | Claude Agent SDK |

Use [Delegate's fallback policy](../../delegate/SKILL.md#choose-the-runner) for unavailable runners. Substitute automatically, preserve the requested row count, and disclose each substitution and any loss of model diversity. The calling workflow still owns its completion criteria and minimum completed candidate count.

## Reviewers

[Interrogate's adversarial route](../../interrogate/references/adversarial.md) and [Plan-dispatch](../../plan-dispatch/SKILL.md) require both rows to complete independent reviews with the same filled prompt. A model the user names explicitly replaces that row's default for the run. Use [Delegate's fallback policy](../../delegate/SKILL.md#choose-the-runner) to fill unavailable or failed review assignments. Substitution preserves the required review count and independent contexts.

| Row | Model              | Parameters         | Runner      |
| --- | ------------------ | ------------------ | ----------- |
| A   | `gpt-6-astra`      | effort `medium`    | Codex       |
| C   | `claude-fable-5-1` | no effort override | Claude Agent SDK |
