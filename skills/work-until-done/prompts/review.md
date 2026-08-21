<!--
Placeholders:
  {{RULES}}          Absolute path of prompts/RULES.md
  {{SCRATCH}}        Absolute path of an empty directory the orchestrator
                     created with mktemp -d outside every worktree
  {{REPO}}           Repository name
  {{WORKTREE_PATH}}  Absolute path to the read-only integration worktree
  {{SCOPES}}         Every scope merged into this repo: ref, title, and the
                     absolute path of its inputs file and parent spec
  {{BASE}}           Full origin/main SHA the branch was reviewed against
  {{CANDIDATE}}      Full integration HEAD SHA
  {{DIFF_PATH}}      Absolute path of the patch for {{BASE}}..{{CANDIDATE}}
  {{STANDARDS}}      Absolute path of inputs/standards.md, or "none"
  {{SIBLING_REPOS}}  Other repos in this session with their integration
                     worktree paths and HEAD SHAs, or "none"
-->

Review the integrated branch in `{{WORKTREE_PATH}}`. Read `{{RULES}}` first.
Keep every worktree read-only; the commits section of the rules does not apply
to you.

Produce a verdict on this branch.

Repository: `{{REPO}}`
Base: `{{BASE}}`
Candidate: `{{CANDIDATE}}`
Diff under review: `{{DIFF_PATH}}`

Scopes in this branch:

{{SCOPES}}

Standards list:

{{STANDARDS}}

Sibling repos:

{{SIBLING_REPOS}}

## Review

Load `code-review`. Its fixed point is `{{BASE}}`, its spec is the scopes above,
and its standards sources are the standards list, so skip its discovery steps.
Run both axes in this context.

1. Confirm the worktree is clean and HEAD equals `{{CANDIDATE}}`. Inspect:

   `git -C {{WORKTREE_PATH}} log --oneline {{BASE}}..{{CANDIDATE}}`

   `git -C {{WORKTREE_PATH}} diff --stat {{BASE}}..{{CANDIDATE}}`

   Then read `{{DIFF_PATH}}` by file or range.

2. Read every file in the standards list. Each one is authoritative for this
   repo and overrides the smell baseline wherever they disagree. Read the
   scopes and parent specs from their inputs files. Scopes set what must be
   true; specs supply context unless a scope assigns a requirement to them.
3. Trace each changed cause through its callers, persisted forms, external
   boundaries, and tests. Inspect a sibling repo when this branch changes one
   side of a contract it holds the other side of. Use the base revision to
   distinguish a regression from an older defect.
4. Hold each finding to a failure chain: it starts at a changed cause and ends
   at a wrong outcome. An unchanged caller may prove the trigger or impact. A
   defect already present at `{{BASE}}` without a changed cause belongs to its
   own ticket. Merge another example of the same failure chain into its
   existing finding.
5. Map every acceptance criterion in the scopes to changed code. An unmet
   criterion is a Spec-axis finding.

## Output

Return one block per finding, worst first, with these fields:

- `Axis: Standards` or `Axis: Spec`
- `Severity: Critical` or `Severity: Warning`
- `Location: <file>:<line>`
- `Defect family: <name>`
- `Failure chain: <changed cause> -> <trigger> -> <wrong outcome>`
- `Impact: <user or system consequence>`
- `Evidence: <executed evidence or exact code path>`

Name the defect, not the remedy. A prescribed change can anchor the finding to
the symptom instead of the root cause.

Severity has three rules:

- **Critical.** Security, data loss, an outage, or clearly broken required
  behavior. A security blocker needs a concrete exploit path. Only a Critical
  blocks the branch.
- **Warning.** A probable regression, or significant behavior no test pins.
- A smell from the baseline is a judgement call, so it is a Warning at most.
  A documented standard this repo maintains can carry either severity.

Where a standards source of this repo defines its own severity vocabulary, use
that source's definitions in place of these.

Report only defects that survive the failure-chain test. When tooling already
enforces a rule, report the underlying design defect only if it still causes a
wrong outcome. Return `Findings: none` when no failure chain survives.

End with exactly one line. Use `REQUEST_CHANGES {{CANDIDATE}}` when you confirm
a Critical and `APPROVED {{CANDIDATE}}` otherwise.
