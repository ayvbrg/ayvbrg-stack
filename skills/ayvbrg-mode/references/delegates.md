# Delegate roles

Role names follow [pstack setup-pstack](https://github.com/cursor/plugins/blob/ca782ed8b3c2c521cead8e1720d55c3a5dbf2347/pstack/skills/setup-pstack/SKILL.md); the table records your selected models and runner parameters. Explicit session choices override saved defaults without changing this file.

Use the calling workflow's role directly. Repeated roles form ordered panels; dispatch every member. The `arena cross-judge pool` selects one member from a vendor other than the parent's; Fable and the other Claude models are one vendor. [Delegate](../../delegate/SKILL.md) owns parameter validation, dispatch, fallback, and acceptance.

| Role                       | Member | Model                  | Parameters                           | Runner        |
| -------------------------- | ------ | ---------------------- | ------------------------------------ | ------------- |
| feature                    | —      | `claude-opus-5-5`      | effort `high`, thinking `adaptive`   | `claude-code` |
| refactoring                | —      | `claude-opus-5-5`      | effort `high`, thinking `adaptive`   | `claude-code` |
| bug-fix                    | —      | `claude-opus-5-5`      | effort `high`, thinking `adaptive`   | `claude-code` |
| perf-issue                 | —      | `gpt-6.1-sol`          | effort `high`                        | `codex`       |
| hillclimb                  | —      | `claude-opus-5-5`      | effort `medium`, thinking `adaptive` | `claude-code` |
| judgment and prose         | —      | `claude-fable-5-2`     | effort `medium`, thinking `adaptive` | `claude-code` |
| hardest tasks              | —      | `claude-fable-5-2`     | effort `high`, thinking `adaptive`   | `claude-code` |
| research                   | —      | `gpt-6.1-sol`          | effort `medium`                      | `codex`       |
| arena runners              | A      | `claude-opus-5-5`      | effort `high`, thinking `adaptive`   | `claude-code` |
| arena runners              | B      | `gpt-6.1-sol`          | effort `high`                        | `codex`       |
| arena runners              | C      | `gemini-4-neon`        | effort `high`                        | `antigravity` |
| arena cross-judge pool     | A      | `claude-opus-5-5`      | effort `high`, thinking `adaptive`   | `claude-code` |
| arena cross-judge pool     | B      | `gpt-6.1-sol`          | effort `high`                        | `codex`       |
| arena cross-judge pool     | C      | `gemini-4-neon`        | effort `high`                        | `antigravity` |
| swarm workers              | —      | `gpt-6.1-sol`          | effort `medium`                      | `codex`       |
| interrogate reviewers      | A      | `claude-opus-5-5`      | effort `high`, thinking `adaptive`   | `claude-code` |
| interrogate reviewers      | B      | `gpt-6.1-sol`          | effort `high`                        | `codex`       |
| merger                     | —      | `claude-opus-5-5`      | effort `medium`, thinking `adaptive` | `claude-code` |
| ci-watcher                 | —      | `claude-opus-5-5`      | effort `medium`, thinking `adaptive` | `claude-code` |
| comment-sicko              | —      | `gpt-6.1-sol`          | effort `medium`                      | `codex`       |
