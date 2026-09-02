# Delegate roles

Use these roles unless the caller supplies a delegate specification. Each role is the single source for its CLI, model, and default parameters.

| Role               | Skill             | Model                       | Parameters         |
| ------------------ | ----------------- | --------------------------- | ------------------ |
| Heavy reasoning    | `codex-cli`       | `gpt-5.6-sol`               | effort `high`      |
| Cheap explorer     | `omp-cli`         | `opencode-go/glm-5.3-flash` | effort `high`      |
| Prose and judgment | `claude-code-cli` | `fable`                     | no effort override |

## Diversity panel

Start the available rows together. Cross-family disagreement is the reason to use this panel.

| Row | Skill             | Model         | Parameters                  |
| --- | ----------------- | ------------- | --------------------------- |
| A   | `codex-cli`       | `gpt-5.6-sol` | effort `high`               |
| B   | `cursor-sdk`      | `grok-4.6`    | effort `xhigh`, fast `true` |
| C   | `claude-code-cli` | `fable`       | no effort override          |

If a CLI is unavailable, run the remaining rows. Continue with one row when only one works, and state that the result lacks cross-model corroboration. A workflow that needs at least two completed candidates may keep its stricter minimum.

## Reviewers

Code review starts every row here, one reviewer per row, with the same filled prompt. The `interrogate` skill and the work-until-done review step both use this table. A model the user names explicitly replaces that row's default for the run. The panel's degradation rule applies.

| Row | Skill             | Model         | Parameters         |
| --- | ----------------- | ------------- | ------------------ |
| A   | `codex-cli`       | `gpt-5.6-sol` | effort `high`      |
| B   | `claude-code-cli` | `opus`        | no effort override |
