# Delegate roles

Role names follow [pstack setup-pstack](https://github.com/cursor/plugins/blob/main/pstack/skills/setup-pstack/SKILL.md); the table records your selected models and runner parameters. Explicit session choices override saved defaults without changing this file.

Use the calling workflow's role directly. Repeated roles form ordered panels; dispatch every member. The `arena cross-judge pool` selects one member, preferring a different model family from the parent. [Delegate](../../delegate/SKILL.md) owns parameter validation, dispatch, fallback, and acceptance.

| Role                       | Member | Model              | Parameters                           | Runner        |
| -------------------------- | ------ | ------------------ | ------------------------------------ | ------------- |
| feature                    | —      | `gpt-6-sol`        | effort `high`                        | `codex`       |
| refactoring                | —      | `gpt-6-sol`        | effort `high`                        | `codex`       |
| bug-fix                    | —      | `gpt-6-sol`        | effort `high`                        | `codex`       |
| perf-issue                 | —      | `gpt-6-sol`        | effort `high`                        | `codex`       |
| hillclimb                  | —      | `gpt-6-sol`        | effort `high`                        | `codex`       |
| judgment and prose         | —      | `claude-fable-5-1` | effort `medium`, thinking `adaptive` | `claude-code` |
| hardest tasks              | —      | `gpt-6-astra`      | effort `high`                        | `codex`       |
| how explorer               | —      | `claude-opus-5-5`  | effort `medium`, thinking `adaptive` | `claude-code` |
| how explainer              | —      | `claude-fable-5-1` | effort `medium`, thinking `adaptive` | `claude-code` |
| why investigators          | —      | `claude-opus-5-5`  | effort `medium`, thinking `adaptive` | `claude-code` |
| research                   | —      | `gpt-6-astra`      | effort `medium`                      | `codex`       |
| multi-phase plan explorer  | —      | `claude-opus-5-5`  | effort `medium`, thinking `adaptive` | `claude-code` |
| why synthesizer            | —      | `claude-opus-5-5`  | effort `max`, thinking `adaptive`    | `claude-code` |
| reflect tooling            | —      | `gpt-6-sol`        | effort `high`                        | `codex`       |
| reflect judgment           | —      | `claude-opus-5-5`  | effort `high`, thinking `adaptive`   | `claude-code` |
| reflect divergent          | —      | `claude-opus-5-5`  | effort `high`, thinking `adaptive`   | `claude-code` |
| reflect synthesizer        | —      | `claude-opus-5-5`  | effort `high`, thinking `adaptive`   | `claude-code` |
| arena runners              | A      | `claude-fable-5-1` | effort `high`, thinking `adaptive`   | `claude-code` |
| arena runners              | B      | `gpt-6-astra`      | effort `high`                        | `codex`       |
| arena cross-judge pool     | A      | `claude-fable-5-1` | effort `high`, thinking `adaptive`   | `claude-code` |
| arena cross-judge pool     | B      | `gpt-6-astra`      | effort `high`                        | `codex`       |
| swarm workers              | —      | `claude-opus-5-5`  | effort `medium`, thinking `adaptive` | `claude-code` |
| architect runners          | A      | `claude-fable-5-1` | effort `high`, thinking `adaptive`   | `claude-code` |
| architect runners          | B      | `gpt-6-astra`      | effort `high`                        | `codex`       |
| interrogate reviewers      | A      | `claude-opus-5-5`  | effort `high`, thinking `adaptive`   | `claude-code` |
| interrogate reviewers      | B      | `gpt-6-sol`        | effort `high`                        | `codex`       |
| implement-spec implementer | —      | `gpt-6-sol`        | effort `high`                        | `codex`       |
| implement-spec explorer    | —      | `claude-opus-5-5`  | effort `medium`, thinking `adaptive` | `claude-code` |
| implement-spec merger      | —      | `claude-opus-5-5`  | effort `medium`, thinking `adaptive` | `claude-code` |
| ci-watcher                 | —      | `gpt-6-luna`       | effort `medium`                      | `codex`       |
| comment-sicko              | —      | `gpt-6-luna`       | effort `medium`                      | `codex`       |
