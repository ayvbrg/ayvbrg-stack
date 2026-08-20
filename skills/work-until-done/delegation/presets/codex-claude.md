### Codex/Claude preset

**You keep orchestration. Codex makes product edits; Claude returns review
verdicts.**

Use this preset only when the user selects it. Before the first delegate run,
read these global contracts in full:

- `~/.claude/skills/DELEGATION.md`
- `~/.claude/skills/codex-cli/SKILL.md`
- `~/.claude/skills/claude-code-cli/SKILL.md`

The delegation contract's run-record and parent-acceptance rules govern every
Codex and Claude run. Each `task.md` contains the fully substituted role prompt
and states that the delegate may not spawn child agents.

| Session role                       | Runs on                            |
| ---------------------------------- | ---------------------------------- |
| Session planner                    | Orchestrator                       |
| Issue implementer and review fixer | `codex-cli`, `gpt-5.6-sol`         |
| Adversarial reviewer               | `claude-code-cli`, `claude-opus-5` |
| PR author                          | Orchestrator                       |

The orchestrator keeps issue claims, provisioning, candidate gates, finding
triage, merge operations, `STATE.md`, GitHub publication, and the final report.
Run the planner and PR prompts directly and accept the common result shapes.

Every product-file edit comes from a Codex run. This includes implementer,
gate-fixer, review-fixer, scope-reduction, integration-fixer, and
conflict-resolution edits. The orchestrator may execute and finalize a clean
merge. A conflict that needs file edits routes to a Codex fixer.

Every review verdict comes from a fresh Claude run. Reviewers stay read-only by
task contract. The parent verifies that HEAD still names the candidate SHA and
the tree remains clean before accepting `APPROVED` or `REQUEST_CHANGES`.

#### Codex edits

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

#### Claude reviews

Follow `claude-code-cli`, replacing its permission-mode command with:

```bash
claude -p "$(<"$DELEGATION_TASK_FILE")" \
  --model claude-opus-5 \
  --dangerously-skip-permissions \
  --tools default \
  --add-dir "$DELEGATION_POLICY_DIR" \
  --output-format stream-json \
  --verbose
```

Keep the skill's working-directory wrapper, stderr capture, `tee` stream,
result and usage extraction, manifest finalization, and parent acceptance.
Leave `--effort` unset so Opus 5 uses Claude Code's default `high`. The default
toolset keeps live `WebSearch` available.

Codex runs without its sandbox. Claude bypasses permission checks. Both
processes therefore have host-level authority. This preset intentionally
overrides the global skills' normal safety defaults. Task authorization remains
limited to the named checkout and role. Review runs have no authority to edit,
commit, or write to GitHub.

Record each run directory and every native usage and cost field in `STATE.md`.
A provider failure stays failed. Retry the same provider only after its cause
changes; never fall back to another preset or the orchestrator silently.

**Complete when:** every product edit and review verdict has a completed,
parent-verified delegation record, and every orchestrator-owned role and
transition is recorded in `STATE.md`.
