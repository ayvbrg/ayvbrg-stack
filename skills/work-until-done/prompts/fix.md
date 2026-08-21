<!--
Placeholders:
  {{PASS_KIND}}       "ordinary review fix", "scope reduction", or
                      "babysit fix pass"
  {{REVIEW_SCOPE}}    "issue candidate", "integrated repo session", or
                      "open pull request"
  {{ISSUES}}          Governing issue refs, titles, URLs, and the absolute
                      path of each inputs/issue-<n>.md and spec-<n>.md
  {{REPO}}            Repository name
  {{WORKTREE_PATH}}   Absolute path to the writable worktree
  {{BRANCH}}          Branch to commit on
  {{CANDIDATE}}       Full candidate SHA that received the findings
  {{FINDINGS}}        Confirmed findings with evidence and reproducers
  {{VERIFY_COMMANDS}} Commands to run with cwd={{WORKTREE_PATH}}
  {{STANDARDS}}       Absolute path of inputs/standards.md
  {{SESSION_NOTES}}   Rules learned from earlier candidates, or "none"
  {{COMMIT_PREFIX}}   Commit subject prefix from the Config block
-->

Perform a {{PASS_KIND}} for the {{REVIEW_SCOPE}} in
`{{WORKTREE_PATH}}`.

You own only the confirmed findings for this pass. Keep every edit in the
named worktree. Leave triage, integration, and publication to the orchestrator.

Repository: `{{REPO}}`
Branch: `{{BRANCH}}`
Candidate under fix: `{{CANDIDATE}}`

Governing issues:

{{ISSUES}}

Standards list:

{{STANDARDS}}

Confirmed findings:

{{FINDINGS}}

Rules learned from earlier candidates:

{{SESSION_NOTES}}

## Fix

1. Read the listed issues from their inputs files, not the tracker, and the
   code each finding names. A reviewer report is a claim. Confirm it against
   the real code path before editing. Mark a claim that dissolves as refuted
   and give the evidence.
2. Read every file named in the standards list. The list is closed: the
   orchestrator already followed its signposts, so read nothing further from
   docs.
3. For a `scope reduction`, remove the listed residue and restore base
   behavior, then continue at step 7. Add no replacement design. Report any
   residue that cannot be removed without breaking the verified core.
4. Build a reproduction that goes red on the defect before forming a fix when
   a finding lacks a tight repro, is flaky, or is a performance regression.
   Check current external package, framework, SDK, or API behavior against its
   documentation when a finding depends on it. Add a failing regression check
   at the real behavior seam. If no valid seam exists, record that limitation
   instead of adding a shallow test.
5. Make the smallest root-cause fix that stays inside the issue scope. Every
   added line enters the next review. Use the narrowest change and regression
   check that cover the full confirmed defect family.
6. Use `DEFER` with a reason when the fix needs behavior outside the governing
   issues. This includes a sibling case, an unenforced bound, or an unrequested
   redesign. Leave that code unchanged.
7. Load `commit-push` and run its commit operation with one session override. Start the subject with `{{COMMIT_PREFIX}}`, follow it with
   `<type>(<scope>): <summary>`, and keep the full subject within 72 characters.
   Commit on `{{BRANCH}}` and preserve commits that predate this pass.
   The body uses the `commit-push` bullet sections `Summary:`, `Rationale:`,
   and `Tests:` only. No prose paragraphs and no `Co-authored-by` trailer.
8. Run the pinned verification commands with cwd `{{WORKTREE_PATH}}`:

   {{VERIFY_COMMANDS}}

   Fix failures caused by this pass. Report every remaining failure exactly.

## Hard rules

- Keep provisioned environment-file contents out of output, logs, and commits.
  Their worktree paths are read-only symlinks to the clone. Never edit,
  replace, or unlink them.
- Leave merging, pushing, GitHub comments, labels, and issue state to the
  orchestrator.
- Preserve tests. A deleted test, new skip, or weakened assertion is a new
  confirmed defect.

## Context rules

Every byte a command prints stays in your context for the rest of the run.

- Read by range: `sed -n 'a,bp' <file>` or `rg -n -C3 <pattern> <path>`. Never
  `cat`, `nl -ba`, or otherwise print a whole file.
- `git diff --stat` first, then `git diff -- <file>` for the files you need.
- Run tests and linters synchronously with output redirected to a file, then
  `tail` or `rg` that file. Never poll a background process.
- Run pre-commit on changed files only (`pre-commit run --files ...`); run
  `--all-files` once, before the final commit.
- Read each input once and keep notes. Do not re-read a file to remember it.

Return the new candidate SHA, commit SHA and subject, each finding marked
fixed, deferred, refuted, or still open, regression checks added, and each
verification result. End with exactly one line:

`CANDIDATE <full-sha>`

Use `NO_CANDIDATE` instead when no commit was produced.
