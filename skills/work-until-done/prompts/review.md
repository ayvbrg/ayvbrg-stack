<!--
Placeholders:
  {{REPO}}               Repository name
  {{WORKTREE_PATH}}      Absolute path to the read-only candidate worktree
  {{ISSUES}}             Governing issue refs, titles, URLs, and the absolute
                         path of each inputs/issue-<n>.md and spec-<n>.md
  {{BASE}}               Full base SHA
  {{CANDIDATE}}          Full candidate SHA
  {{PREVIOUS_CANDIDATE}} Full SHA the last completed round reviewed, or
                         "none" for a full round
  {{DIFF_PATH}}          Absolute path of the patch this round reviews
  {{STANDARDS}}          Absolute path of inputs/standards.md, or "none"
  {{RELATED_CANDIDATES}} Related repo, worktree, base, and candidate SHAs from
                         the same issue or dependency, or "none"
  {{REVIEW_HISTORY}}     Completed review ledger for this scope, including
                         inherited issue-candidate entries, or "none"
-->

Review the exact candidate in `{{WORKTREE_PATH}}`. Keep every worktree
read-only.

You own an independent verdict on this candidate. Leave fixes, finding triage,
state, and publication to the orchestrator.

Repository: `{{REPO}}`
Base: `{{BASE}}`
Candidate: `{{CANDIDATE}}`
Previous candidate: `{{PREVIOUS_CANDIDATE}}`
Diff under review: `{{DIFF_PATH}}`

Governing issues and parent specs:

{{ISSUES}}

Standards list:

{{STANDARDS}}

Related candidates:

{{RELATED_CANDIDATES}}

Review history through the last completed round:

{{REVIEW_HISTORY}}

## Review

Load `code-review` and run both of its axes yourself. You are its axis agent.
Its fixed point is `{{BASE}}`, its spec is the governing issues, its standards
sources are listed above, and its smell baseline applies on top of them.
Perform both axes in this one run and keep all fan-out with the orchestrator.

1. Confirm the worktree is clean and HEAD equals `{{CANDIDATE}}`. Inspect:

   `git -C {{WORKTREE_PATH}} log --oneline {{BASE}}..{{CANDIDATE}}`

   `git -C {{WORKTREE_PATH}} diff --stat {{BASE}}..{{CANDIDATE}}`

   Then read `{{DIFF_PATH}}`, by file or range, not in one dump. When the
   previous candidate is `none`, that patch is the whole candidate. Otherwise
   it is only what changed since the last round: review that delta in full,
   check every open or historical Critical in the ledger against the
   candidate, and read unchanged candidate code only where the delta calls
   into it. Do not re-review the rest of the candidate; an earlier round
   already did.

2. Read every file named in the standards list. Each one is authoritative for
   this repo and overrides the smell baseline wherever they disagree. The list
   is closed: the orchestrator already followed its signposts, so read nothing
   further from docs. Read the governing issues and parent specs from their
   inputs files, not from the tracker. Issues set scope; specs supply context
   unless the issue delegates a requirement to them.
3. Trace each changed cause through its callers, persisted forms, external
   boundaries, and tests. Inspect related candidates when they change another
   side of the same contract. Use the base revision to distinguish a candidate
   regression from an older defect.
4. Hold each finding to a failure chain: it starts at a changed cause and ends
   at a wrong outcome. An unchanged caller may prove the trigger or impact. A
   defect already present at `{{BASE}}` without a changed cause belongs to its
   own ticket.
5. Use the history as a coverage ledger, not proof. Check every historical
   Critical against the candidate. Cite its ledger ID when it remains open or
   reopens. Keep fixed, deferred, and refuted entries closed unless changed
   code or new evidence breaks the recorded disposition. Merge another example
   of the same failure chain into its existing finding.

The implementer's report, verification evidence, and current-round sibling
report are absent on purpose. Judge the repository state and the governing
issues. The supplied review history is the only session state used for this
review; leave `STATE.md` and sibling-agent output unread.

Use read-only commands and probes. A command that may edit tracked files or
shared generated state belongs to the orchestrator.

## Context rules

Every byte a command prints stays in your context for the rest of the run.

- Read by range: `sed -n 'a,bp' <file>` or `rg -n -C3 <pattern> <path>`. Never
  `cat`, `nl -ba`, or otherwise print a whole file.
- `git diff --stat` first, then `git diff -- <file>` for the files you need.
- Run a test or probe synchronously with its output redirected to a file, then
  `tail` or `rg` that file. Never poll a background process.
- Read each input once and keep notes. Do not re-read a file to remember it.

## Output

Return one block per finding, worst first, with these fields:

- `Finding: NEW` or `Finding: <ledger-id> REOPENED`
- `Axis: Standards` or `Axis: Spec`
- `Severity: Critical` or `Severity: Warning`
- `Location: <file>:<line>`
- `Defect family: <name>`
- `Failure chain: <changed cause> -> <trigger> -> <wrong outcome>`
- `Impact: <user or system consequence>`
- `Evidence: <executed evidence or exact code path>`

Keep the axes separate in the field, and rank by severity within the list. The
orchestrator gates on severity, so a single ordering is what it needs.

Name the defect, not the remedy. The fixer owns how to fix it and has context
this review is denied on purpose, so a prescribed change anchors it to the
symptom site instead of the root cause.

Severity has three rules:

- **Critical.** Security, data loss, an outage, or clearly broken required
  behavior. A security blocker needs a concrete exploit path. Only a Critical
  blocks the candidate.
- **Warning.** A probable regression, or significant behavior no test pins.
- A smell from the baseline is a judgement call, so it is a Warning at most.
  A documented standard this repo maintains can carry either severity.

Where a standards source of this repo defines its own severity vocabulary, use
that source's definitions in place of these.

Skip anything the repo's tooling already enforces, and report the design
problem behind a violation rather than the violation. Return no praise, no
style nits, no speculative refactors. Return `Findings: none` when no failure
chain survives.

End with exactly one line. Use `REQUEST_CHANGES {{CANDIDATE}}` when you confirm
a Critical and `APPROVED {{CANDIDATE}}` otherwise.
