# Delegate roles

Role names follow [pstack setup-pstack](https://github.com/cursor/plugins/blob/main/pstack/skills/setup-pstack/SKILL.md); the table records your selected models and runner parameters. Explicit session choices override saved defaults without changing this file.

Use the calling workflow's role directly. Repeated roles form ordered panels; dispatch every member. The `arena cross-judge pool` selects one member, preferring a different model family from the parent. [Delegate](../../delegate/SKILL.md) owns parameter validation, dispatch, fallback, and acceptance.

| Role                       | Member | Model                             | Parameters                           | Runner        |
| -------------------------- | ------ | --------------------------------- | ------------------------------------ | ------------- |
| feature                    | —      | `gpt-6-sol`                       | effort `medium`                      | `codex`       |
| refactoring                | —      | `gpt-6-sol`                       | effort `medium`                      | `codex`       |
| bug-fix                    | —      | `gpt-6-sol`                       | effort `high`                        | `codex`       |
| perf-issue                 | —      | `gpt-6-sol`                       | effort `medium`                      | `codex`       |
| hillclimb                  | —      | `gpt-6-sol`                       | effort `medium`                      | `codex`       |
| judgment and prose         | —      | `claude-fable-5-1`                | effort `medium`, thinking `adaptive` | `claude-code` |
| hardest tasks              | —      | `gpt-6-astra`                     | effort `medium`                      | `codex`       |
| how explorer               | —      | `gpt-6-luna`                      | effort `high`                        | `codex`       |
| how explainer              | —      | `gpt-6-sol`                       | effort `medium`                      | `codex`       |
| why investigators          | —      | `gpt-6-luna`                      | effort `medium`                      | `codex`       |
| research                   | —      | `gpt-6-luna`                      | effort `high`                        | `codex`       |
| multi-phase plan explorer  | —      | `gpt-6-luna`                      | effort `high`                        | `codex`       |
| why synthesizer            | —      | `gpt-6-sol`                       | effort `medium`                      | `codex`       |
| reflect tooling            | —      | `gpt-6-sol`                       | effort `high`                        | `codex`       |
| reflect judgment           | —      | `gpt-6-astra`                     | effort `medium`                      | `codex`       |
| reflect divergent          | —      | `claude-fable-5-1`                | effort `medium`, thinking `adaptive` | `claude-code` |
| reflect synthesizer        | —      | `claude-fable-5-1`                | effort `medium`, thinking `adaptive` | `claude-code` |
| arena runners              | A      | `claude-opus-5-5`                 | effort `medium`, thinking `adaptive` | `claude-code` |
| arena runners              | B      | `gpt-6-sol`                       | effort `high`                        | `codex`       |
| arena cross-judge pool     | A      | `gpt-6-astra`                     | effort `medium`                      | `codex`       |
| arena cross-judge pool     | B      | `claude-fable-5-1`                | effort `medium`, thinking `adaptive` | `claude-code` |
| swarm workers              | —      | `opencode-go/deepseek-v4.1-flash` | effort `high`                        | `codex`       |
| architect runners          | A      | `claude-fable-5-1`                | effort `medium`, thinking `adaptive` | `claude-code` |
| architect runners          | B      | `gpt-6-astra`                     | effort `medium`                      | `codex`       |
| interrogate reviewers      | A      | `claude-opus-5-5`                 | effort `medium`, thinking `adaptive` | `claude-code` |
| interrogate reviewers      | B      | `gpt-6-astra`                     | effort `medium`                      | `codex`       |
| implement-spec implementer | —      | `gpt-6-sol`                       | effort `medium`                      | `codex`       |
| implement-spec explorer    | —      | `opencode-go/deepseek-v4.1-flash` | effort `high`                        | `codex`       |
| implement-spec merger      | —      | `gpt-6-sol`                       | effort `low`                         | `codex`       |
| ci-watcher                 | —      | `gpt-6-luna`                      | effort `medium`                      | `codex`       |
| comment-sicko              | —      | `gpt-6-luna`                      | effort `medium`                      | `codex`       |
