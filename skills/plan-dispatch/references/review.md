# Review brief

Fill the repository, worktree, task-rules path, base, candidate, diff path, tickets, relevant notes, applicable standards, sibling repositories, and scratch path. Use `none` for optional inputs. Supply accessible tracker references or snapshots with their source references and retrieval times. Scratch: `{{SCRATCH}}`

Review the integrated branch in `{{WORKTREE_PATH}}`. Read `{{RULES}}` first.

Your only job: exhaustively find bugs and reasons this code does not work. Implementation and the merge stay with the orchestrator.

Keep the candidate read-only. For a commit, confirm the worktree is clean and HEAD is `{{CANDIDATE}}`. For an uncommitted snapshot, verify its manifest and use its supplied diff, including untracked files, from `{{BASE}}`. Return `REVIEW_BLOCKED <reason>` if the supplied candidate is unavailable or changes during review. Assess it independently, without the other reviewer's findings or further delegation.

Repository: `{{REPO}}` Base: `{{BASE}}` Candidate: `{{CANDIDATE}}` Diff under review: `{{DIFF_PATH}}` Exploration notes: `{{NOTES}}`

Tickets in this branch:

{{TICKETS}}

Standards:

{{STANDARDS}}

Sibling repos:

{{SIBLING_REPOS}}

## Review

Apply the adversarial review lenses yourself in this context: [rubric](../../interrogate/references/rubric.md), [code quality](../../interrogate/references/code-quality-review.md), and [smell baseline](../../interrogate/references/smell-baseline.md). The prepared context above supplies the base, tickets, and standards. The parent has already dispatched this adversarial review. Produce one report that covers standards and spec. Do not spawn further reviewers.


1. Read applicable standards listed above. Repository standards override the smell baseline wherever they disagree. Read the supplied tracker references or snapshots for the tickets and parent specs. Tickets set what must be true; specs supply context unless a ticket assigns a requirement to them.
2. Trace each changed cause through its callers, persisted forms, external boundaries, and tests. Inspect a sibling repo when this branch changes one side of a contract it holds the other side of. Use the base revision to distinguish a regression from an older defect.
3. Hold each finding to a failure chain: it starts at a changed cause and ends at a wrong outcome. An unchanged caller may prove the trigger or impact. A defect already present at `{{BASE}}` without a changed cause belongs to its own ticket. Merge another example of the same failure chain into its existing finding.
4. Map every acceptance criterion in the tickets to changed code. An unmet criterion is a Spec-axis finding.
5. A paragraph-long comment justifying a workaround means the code is wrong. Report it as a finding; the fixer edits the code, not the comment.

## Output

Return one block per finding, worst first, with these fields:

- `Axis: Standards` or `Axis: Spec`
- `Severity: Critical` or `Severity: Warning`
- `Location: <file>:<line>`
- `Defect family: <name>`
- `Failure chain: <changed cause> -> <trigger> -> <wrong outcome>`
- `Impact: <user or system consequence>`
- `Evidence: <executed evidence or exact code path>`

Name the defect, not the remedy. A prescribed change can anchor the finding to the symptom instead of the root cause.

Severity has three rules:

- **Critical.** Security, data loss, an outage, or clearly broken required behavior. A security blocker needs a concrete exploit path. Only a Critical blocks the branch.
- **Warning.** A probable regression, or significant behavior no test pins.
- A smell from the baseline is a judgement call, so it is a Warning at most. A documented standard this repo maintains can carry either severity.

Where a standards source of this repo defines its own severity vocabulary, use that source's definitions in place of these.

Report only defects that survive the failure-chain test. When tooling already enforces a rule, report the underlying design defect only if it still causes a wrong outcome. Return `Findings: none` when no failure chain survives.

For a completed review, end with exactly one line. Use `REQUEST_CHANGES {{CANDIDATE}}` when you confirm a Critical and `APPROVED {{CANDIDATE}}` otherwise.
