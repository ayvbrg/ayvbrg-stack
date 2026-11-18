# Delegate roles

Role names follow [pstack setup-pstack](https://github.com/cursor/plugins/blob/bf0c7cd80abdbf7fe47b634978a7d1b4071f71a7/pstack/skills/setup-pstack/SKILL.md); the table records your selected models and runner parameters. Explicit session choices override saved defaults without changing this file.

Use the calling workflow's role directly. Repeated roles form ordered panels; dispatch every member. The `arena cross-judge pool` selects one member from a vendor other than the parent's; Fable and the other Claude models are one vendor. [Delegate](../../delegate/SKILL.md) owns parameter validation, dispatch, fallback, and acceptance.

| Role                       | Member | Model                  | Parameters                           | Runner        |
| -------------------------- | ------ | ---------------------- | ------------------------------------ | ------------- |
| feature                    | —      | `claude-opus-5-5`      | effort `high`, thinking `adaptive`   | `claude-code` |
| refactoring                | —      | `claude-opus-5-5`      | effort `high`, thinking `adaptive`   | `claude-code` |
| bug-fix                    | —      | `claude-opus-5-5`      | effort `high`, thinking `adaptive`   | `claude-code` |
| perf-issue                 | —      | `openai/gpt-6.2-sol`   | effort `high`                        | `pi`          |
| hillclimb                  | —      | `claude-opus-5-5`      | effort `medium`, thinking `adaptive` | `claude-code` |
| judgment and prose         | —      | `claude-fable-5-2`     | effort `medium`, thinking `adaptive` | `claude-code` |
| hardest tasks              | —      | `claude-fable-5-2`     | effort `high`, thinking `adaptive`   | `claude-code` |
| research                   | —      | `openai/gpt-6.2-sol`   | effort `medium`                      | `pi`          |
| multi-phase plan explorer  | —      | `claude-opus-5-5`      | effort `medium`, thinking `adaptive` | `claude-code` |
| reflect tooling            | —      | `openai/gpt-6.2-astra` | effort `high`                        | `pi`          |
| reflect judgment           | —      | `claude-opus-5-5`      | effort `high`, thinking `adaptive`   | `claude-code` |
| reflect divergent          | —      | `claude-opus-5-5`      | effort `high`, thinking `adaptive`   | `claude-code` |
| reflect synthesizer        | —      | `claude-opus-5-5`      | effort `high`, thinking `adaptive`   | `claude-code` |
| arena runners              | A      | `claude-opus-5-5`      | effort `high`, thinking `adaptive`   | `claude-code` |
| arena runners              | B      | `openai/gpt-6.2-sol`   | effort `high`                        | `pi`          |
| arena cross-judge pool     | A      | `claude-opus-5-5`      | effort `high`, thinking `adaptive`   | `claude-code` |
| arena cross-judge pool     | B      | `openai/gpt-6.2-sol`   | effort `high`                        | `pi`          |
| swarm workers              | —      | `openai/gpt-6.2-sol`   | effort `medium`                      | `pi`          |
| architect runners          | A      | `claude-opus-5-5`      | effort `high`, thinking `adaptive`   | `claude-code` |
| architect runners          | B      | `openai/gpt-6.2-sol`   | effort `high`                        | `pi`          |
| interrogate reviewers      | A      | `claude-opus-5-5`      | effort `high`, thinking `adaptive`   | `claude-code` |
| interrogate reviewers      | B      | `openai/gpt-6.2-sol`   | effort `high`                        | `pi`          |
| ci-watcher                 | —      | `claude-opus-5-5`      | effort `medium`, thinking `adaptive` | `claude-code` |
| comment-sicko              | —      | `openai/gpt-6.2-sol`   | effort `medium`                      | `pi`          |
