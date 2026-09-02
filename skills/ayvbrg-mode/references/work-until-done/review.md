# Review brief

<!-- Additional placeholders: TICKETS, BASE, CANDIDATE, DIFF_PATH, SIBLING_REPOS. -->
Scratch: `{{SCRATCH}}`

Review the integrated branch in `{{WORKTREE_PATH}}`. Read `{{RULES}}` first.

Your only job: exhaustively find bugs and reasons this code does not work.
Implementation and the merge stay with the orchestrator.

Repository: `{{REPO}}`
Base: `{{BASE}}`
Candidate: `{{CANDIDATE}}`
Diff under review: `{{DIFF_PATH}}`
Exploration notes: `{{NOTES}}`

Tickets in this branch:

{{TICKETS}}

Standards:

{{STANDARDS}}

Sibling repos:

{{SIBLING_REPOS}}

## Review

Apply the `interrogate` lenses yourself in this context: its
`references/rubric.md`, `references/code-quality-review.md`, and
`references/smell-baseline.md`. Its base is `{{BASE}}`, its spec is the tickets
above, and its standards sources are the standards list, so skip its scope,
spec, standards, and dispatch steps. Produce one report that covers standards
and spec. Do not spawn further reviewers.


1. Read every standards file listed above. Each one is authoritative for this
   repo and overrides the smell baseline wherever they disagree. Read the
   tickets and parent specs from the paths above. Tickets set what must be
   true; specs supply context unless a ticket assigns a requirement to them.
2. Trace each changed cause through its callers, persisted forms, external
   boundaries, and tests. Inspect a sibling repo when this branch changes one
   side of a contract it holds the other side of. Use the base revision to
   distinguish a regression from an older defect.
3. Hold each finding to a failure chain: it starts at a changed cause and ends
   at a wrong outcome. An unchanged caller may prove the trigger or impact. A
   defect already present at `{{BASE}}` without a changed cause belongs to its
   own ticket. Merge another example of the same failure chain into its
   existing finding.
4. Map every acceptance criterion in the tickets to changed code. An unmet
   criterion is a Spec-axis finding.
5. A paragraph-long comment justifying a workaround means the code is wrong.
   Report it as a finding; the fixer edits the code, not the comment.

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
