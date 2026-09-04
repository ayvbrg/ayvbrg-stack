# Delegate roles

Use these roles unless the caller supplies a delegate specification. Each role is the single source for its model, default parameters, and CLI runner. Dispatch every row through the **delegate** skill. It spawns a current-harness subagent when the harness serves the model, and runs the CLI runner otherwise.

| Role               | Model                                              | Parameters         | CLI runner  |
| ------------------ | -------------------------------------------------- | ------------------ | ----------- |
| Heavy reasoning    | `gpt-5.6-sol`                                      | effort `high`      | Codex       |
| Cheap explorer     | `opencode-go/glm-5.3-flash`                        | effort `high`      | Codex       |
| Fast miner         | `opencode-go-responses/muse-spark-1.3-contributor` | effort `high`      | Codex       |
| Prose and judgment | `claude-fable-5-1`                                 | no effort override | Claude Code |

Fast miner is for bulk reads where volume beats judgment: transcript mining, log sweeps, and one-pass summaries of many files. Code exploration stays on Cheap explorer.

## Diversity panel

Start the available rows together. Cross-family disagreement is the reason to use this panel.

| Row | Model              | Parameters                  | CLI runner  |
| --- | ------------------ | --------------------------- | ----------- |
| A   | `gpt-5.6-sol`      | effort `high`               | Codex       |
| B   | `grok-4.6`         | effort `xhigh`, fast `true` | Cursor SDK  |
| C   | `claude-fable-5-1` | no effort override          | Claude Code |

If a runner is unavailable, run the remaining rows. Continue with one row when only one works, and state that the result lacks cross-model corroboration. A workflow that needs at least two completed candidates may keep its stricter minimum.

## Reviewers

Code review starts every row here, one reviewer per row, with the same filled prompt. The `interrogate` skill and the work-until-done review step both use this table. A model the user names explicitly replaces that row's default for the run. The panel's degradation rule applies.

| Row | Model         | Parameters         | CLI runner  |
| --- | ------------- | ------------------ | ----------- |
| A   | `gpt-5.6-sol` | effort `high`      | Codex       |
| B   | `opus`        | no effort override | Claude Code |
