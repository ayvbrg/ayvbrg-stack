# Delegate roles

Use these roles unless the caller supplies a delegate specification. Each role supplies its model and CLI runner. Dispatch every row through the [delegate skill](../../delegate/SKILL.md). Honor an explicit effort in the role; otherwise the parent selects it according to [Codex subagents](../../delegate/SKILL.md#codex-subagents). The delegate skill owns native spawning and CLI fallback.

| Role               | Model                                | Parameters         | CLI runner  |
| ------------------ | ------------------------------------ | ------------------ | ----------- |
| Heavy reasoning    | `gpt-6-astra`                        | Parent-selected    | Codex       |
| Implementer        | `gpt-6-astra`                        | effort `medium`    | Codex       |
| Cheap explorer     | `opencode-go/glm-5.3-flash`          | Parent-selected    | Codex       |
| Fast miner         | Parent-selected eligible Codex model | Parent-selected    | Codex       |
| Prose and judgment | `claude-fable-5-1`                   | no effort override | Claude Code |

Fast miner is for bulk reads where volume beats judgment: transcript mining, log sweeps, and one-pass summaries of many files. Code exploration stays on Cheap explorer.

## Diversity panel

Dispatch every requested row together. The default models provide different family perspectives.

| Row | Model              | Parameters                  | CLI runner  |
| --- | ------------------ | --------------------------- | ----------- |
| A   | `gpt-6-astra`      | effort `high`               | Codex       |
| B   | `grok-4.6`         | effort `xhigh`, fast `true` | Cursor SDK  |
| C   | `claude-fable-5-1` | no effort override          | Claude Code |

Use [Delegate's fallback policy](../../delegate/SKILL.md#choose-the-runner) for unavailable runners. Substitute automatically, preserve the requested row count, and disclose each substitution and any loss of model diversity. The calling workflow still owns its completion criteria and minimum completed candidate count.

## Reviewers

[Interrogate's adversarial route](../../interrogate/references/adversarial.md) and [Work until done](../playbooks/work-until-done.md) require both rows to complete independent reviews with the same filled prompt. A model the user names explicitly replaces that row's default for the run. Use [Delegate's fallback policy](../../delegate/SKILL.md#choose-the-runner) to fill unavailable or failed review assignments. Substitution preserves the required review count and independent contexts.

| Row | Model              | Parameters         | CLI runner  |
| --- | ------------------ | ------------------ | ----------- |
| A   | `gpt-6-astra`      | effort `high`      | Codex       |
| C   | `claude-fable-5-1` | no effort override | Claude Code |
