# Delegate roles

Role names follow [pstack setup-pstack](https://github.com/cursor/plugins/blob/164ced10fa576ddf91e1f03b4fa9d1183c8272fe/pstack/skills/setup-pstack/SKILL.md); the table records your selected models and runner parameters. Explicit session choices override saved defaults without changing this file.

Use the calling workflow's role directly. Repeated roles form ordered panels; dispatch every member. The `arena cross-judge pool` selects one member, preferring a different model family from the parent. [Delegate](../../delegate/SKILL.md) owns parameter validation, dispatch, fallback, and acceptance.

| Role                       | Member | Model                | Parameters                           | Runner        |
| -------------------------- | ------ | -------------------- | ------------------------------------ | ------------- |
| feature                    | —      | `claude-opus-5-5`    | effort `high`, thinking `adaptive`   | `claude-code` |
| refactoring                | —      | `claude-opus-5-5`    | effort `high`, thinking `adaptive`   | `claude-code` |
| bug-fix                    | —      | `claude-opus-5-5`    | effort `high`, thinking `adaptive`   | `claude-code` |
| perf-issue                 | —      | `openai/gpt-6.1-sol` | effort `high`                        | `pi`          |
| hillclimb                  | —      | `claude-opus-5-5`    | effort `medium`, thinking `adaptive` | `claude-code` |
| judgment and prose         | —      | `claude-fable-5-2`   | effort `medium`, thinking `adaptive` | `claude-code` |
| hardest tasks              | —      | `openai/gpt-6-astra` | effort `high`                        | `pi`          |
| how explorer               | —      | `openai/gpt-6.1-sol` | effort `medium`                      | `pi`          |
| how explainer              | —      | `openai/gpt-6.1-sol` | effort `high`                        | `pi`          |
| why investigators          | —      | `openai/gpt-6.1-sol` | effort `medium`                      | `pi`          |
| research                   | —      | `openai/gpt-6.1-sol` | effort `medium`                      | `pi`          |
| multi-phase plan explorer  | —      | `claude-opus-5-5`    | effort `medium`, thinking `adaptive` | `claude-code` |
| why synthesizer            | —      | `claude-opus-5-5`    | effort `max`, thinking `adaptive`    | `claude-code` |
| reflect tooling            | —      | `openai/gpt-6-astra` | effort `high`                        | `pi`          |
| reflect judgment           | —      | `claude-opus-5-5`    | effort `high`, thinking `adaptive`   | `claude-code` |
| reflect divergent          | —      | `claude-opus-5-5`    | effort `high`, thinking `adaptive`   | `claude-code` |
| reflect synthesizer        | —      | `claude-opus-5-5`    | effort `high`, thinking `adaptive`   | `claude-code` |
| arena runners              | A      | `claude-opus-5-5`    | effort `high`, thinking `adaptive`   | `claude-code` |
| arena runners              | B      | `openai/gpt-6.1-sol` | effort `high`                        | `pi`          |
| arena cross-judge pool     | A      | `claude-opus-5-5`    | effort `high`, thinking `adaptive`   | `claude-code` |
| arena cross-judge pool     | B      | `openai/gpt-6.1-sol` | effort `high`                        | `pi`          |
| swarm workers              | —      | `openai/gpt-6.1-sol` | effort `medium`                      | `pi`          |
| architect runners          | A      | `claude-opus-5-5`    | effort `high`, thinking `adaptive`   | `claude-code` |
| architect runners          | B      | `openai/gpt-6.1-sol` | effort `high`                        | `pi`          |
| interrogate reviewers      | A      | `claude-opus-5-5`    | effort `high`, thinking `adaptive`   | `claude-code` |
| interrogate reviewers      | B      | `openai/gpt-6.1-sol` | effort `high`                        | `pi`          |
| review-loop reviewer       | —      | `openai/gpt-6.1-sol` | effort `high`                        | `pi`          |
| implement-spec implementer | —      | `claude-opus-5-5`    | effort `high`, thinking `adaptive`   | `claude-code` |
| implement-spec explorer    | —      | `claude-opus-5-5`    | effort `medium`, thinking `adaptive` | `claude-code` |
| implement-spec merger      | —      | `claude-fable-5-2`   | effort `medium`, thinking `adaptive` | `claude-code` |
| ci-watcher                 | —      | `claude-opus-5-5`    | effort `medium`, thinking `adaptive` | `claude-code` |
| comment-sicko              | —      | `openai/gpt-6.1-sol` | effort `medium`                      | `pi`          |
