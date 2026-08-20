### Cursor/Codex preset

**You keep orchestration. Cursor makes product edits; Codex returns review
verdicts.**

Use this preset only when the user selects it. Before the first delegate run,
read these global contracts in full:

- `~/.claude/skills/DELEGATION.md`
- `~/.claude/skills/cursor-sdk/SKILL.md`
- `~/.claude/skills/codex-cli/SKILL.md`

The delegation contract's run-record and parent-acceptance rules govern every
Cursor and Codex run. Each `task.md` contains the fully substituted role prompt
and states that the delegate may not spawn child agents.

| Session role                       | Runs on                                         |
| ---------------------------------- | ----------------------------------------------- |
| Session planner                    | Orchestrator                                    |
| Issue implementer and review fixer | `cursor-sdk`, latest eligible Grok, xhigh, fast |
| Adversarial reviewer               | `codex-cli`, `gpt-5.6-sol`                      |
| PR author                          | Orchestrator                                    |

The orchestrator keeps issue claims, provisioning, candidate gates, finding
triage, merge operations, `STATE.md`, GitHub publication, and the final report.
Run the planner and PR prompts directly and accept the result shapes in the
delegation contract's role table.

Every product-file edit comes from a Cursor run. This includes implementer,
gate-fixer, review-fixer, scope-reduction, integration-fixer, and
conflict-resolution edits. The orchestrator may execute and finalize a clean
merge. When a conflict needs file edits, dispatch a Cursor fixer, verify its
resolution, then finish the merge.

Every review verdict comes from a fresh Codex run. Reviewers stay read-only by
task contract even though the process is unsandboxed. The parent verifies that
HEAD still names the candidate SHA and the tree remains clean before accepting
`APPROVED` or `REQUEST_CHANGES`.

#### Cursor runs

Follow `cursor-sdk` without hard-coding a Grok model ID. Its live catalog must
resolve the newest versioned Grok that exposes `xhigh` and `fast=true`. Apply
this caller override to the skill's generated SDK script. Add `SandboxOptions`
to its `cursor_sdk` import, then replace the `local` argument to `Agent.create`:

```python
local=LocalAgentOptions(
    cwd=target,
    sandbox_options=SandboxOptions(enabled=False),
    auto_review=False,
)
```

Keep the skill's `ModelSelection`, streamed events, final reply, native usage,
and run-record finalization unchanged. Leave `tools` unset so Cursor retains
its standard toolset, including `webSearch`.

#### Codex runs

Follow `codex-cli`, replacing its sandboxed command with this invocation:

```bash
codex exec \
  --dangerously-bypass-approvals-and-sandbox \
  --model gpt-5.6-sol \
  -c model_reasoning_effort="high" \
  --cd "$DELEGATION_TARGET" \
  --json \
  --output-last-message "$DELEGATION_RESULT_FILE" \
  - < "$DELEGATION_TASK_FILE"
```

Keep the skill's stderr capture, `tee` stream, usage extraction, manifest
finalization, and parent acceptance around this command. Pin
`model_reasoning_effort` rather than inheriting it, so the delegate's reasoning
depth stays `high` whatever `~/.codex/config.toml` sets on the host.

Both provider processes run without a sandbox and therefore have host-level
authority. This preset intentionally overrides `codex-cli`'s sandbox boundary.
Task authorization remains limited to the named checkout and role. Commits and
GitHub writes require the authority already granted by the session role; review
runs have neither.

Record each run directory and every native usage field in `STATE.md`. A
provider failure stays failed. Retry the same provider only after its cause
changes; never fall back to the orchestrator or same-harness preset silently.

**Complete when:** every product edit and review verdict has a completed,
parent-verified delegation record, and every orchestrator-owned role and
transition is recorded in `STATE.md`.
