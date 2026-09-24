# Delegate roles

Role names follow [pstack setup-pstack](https://github.com/cursor/plugins/blob/main/pstack/skills/setup-pstack/SKILL.md); the table records your selected models and runner parameters. Explicit session choices override saved defaults without changing this file.

Use the calling workflow's role directly. Repeated roles form ordered panels; dispatch every member. The `arena cross-judge pool` selects one member, preferring a different model family from the parent. [Delegate](../../delegate/SKILL.md) owns parameter validation, dispatch, fallback, and acceptance.

| Role                       | Member | Model                             | Parameters                           | Runner        |
| -------------------------- | ------ | --------------------------------- | ------------------------------------ | ------------- |
| feature                    | —      | `nine-router/cx/gpt-6-sol`        | effort `medium`                      | `codex`       |
| refactoring                | —      | `nine-router/cx/gpt-6-sol`        | effort `medium`                      | `codex`       |
| bug-fix                    | —      | `nine-router/cx/gpt-6-sol`        | effort `high`                        | `codex`       |
| perf-issue                 | —      | `nine-router/cx/gpt-6-sol`        | effort `medium`                      | `codex`       |
| hillclimb                  | —      | `nine-router/cx/gpt-6-sol`        | effort `medium`                      | `codex`       |
| judgment and prose         | —      | `claude-fable-5-1`                | effort `medium`, thinking `adaptive` | `claude-code` |
| hardest tasks              | —      | `nine-router/cx/gpt-6-astra`      | effort `medium`                      | `codex`       |
| how explorer               | —      | `nine-router/cx/gpt-6-luna`       | effort `high`                        | `codex`       |
| how explainer              | —      | `nine-router/cx/gpt-6-sol`        | effort `medium`                      | `codex`       |
| why investigators          | —      | `nine-router/cx/gpt-6-luna`       | effort `medium`                      | `codex`       |
| research                   | —      | `nine-router/cx/gpt-6-luna`       | effort `high`                        | `codex`       |
| multi-phase plan explorer  | —      | `nine-router/cx/gpt-6-luna`       | effort `high`                        | `codex`       |
| why synthesizer            | —      | `nine-router/cx/gpt-6-sol`        | effort `medium`                      | `codex`       |
| reflect tooling            | —      | `nine-router/cx/gpt-6-sol`        | effort `high`                        | `codex`       |
| reflect judgment           | —      | `nine-router/cx/gpt-6-astra`      | effort `medium`                      | `codex`       |
| reflect divergent          | —      | `claude-fable-5-1`                | effort `medium`, thinking `adaptive` | `claude-code` |
| reflect synthesizer        | —      | `claude-fable-5-1`                | effort `medium`, thinking `adaptive` | `claude-code` |
| arena runners              | A      | `claude-opus-5-5`                 | effort `medium`, thinking `adaptive` | `claude-code` |
| arena runners              | B      | `nine-router/cx/gpt-6-sol`        | effort `high`                        | `codex`       |
| arena cross-judge pool     | A      | `nine-router/cx/gpt-6-astra`      | effort `medium`                      | `codex`       |
| arena cross-judge pool     | B      | `claude-fable-5-1`                | effort `medium`, thinking `adaptive` | `claude-code` |
| swarm workers              | —      | `opencode-go/deepseek-v4.1-flash` | effort `high`                        | `codex`       |
| architect runners          | A      | `claude-fable-5-1`                | effort `medium`, thinking `adaptive` | `claude-code` |
| architect runners          | B      | `nine-router/cx/gpt-6-astra`      | effort `medium`                      | `codex`       |
| interrogate reviewers      | A      | `claude-opus-5-5`                 | effort `medium`, thinking `adaptive` | `claude-code` |
| interrogate reviewers      | B      | `nine-router/cx/gpt-6-astra`      | effort `medium`                      | `codex`       |
| implement-spec implementer | —      | `nine-router/cx/gpt-6-sol`        | effort `medium`                      | `codex`       |
| implement-spec explorer    | —      | `opencode-go/deepseek-v4.1-flash` | effort `high`                        | `codex`       |
| implement-spec merger      | —      | `nine-router/cx/gpt-6-sol`        | effort `low`                         | `codex`       |
| ci-watcher                 | —      | `nine-router/cx/gpt-6-luna`       | effort `medium`                      | `codex`       |
| comment-sicko              | —      | `nine-router/cx/gpt-6-luna`       | effort `medium`                      | `codex`       |
