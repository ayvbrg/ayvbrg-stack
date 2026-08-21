<!--
Placeholders:
  {{RULES}}           Absolute path of prompts/RULES.md
  {{SCRATCH}}         Absolute path of an empty directory the orchestrator
                      created with mktemp -d outside every worktree
  {{TICKETS}}         Governing tickets: ref, title, and path or URL of each
                      ticket and parent spec
  {{REPO}}            Repository name
  {{WORKTREE_PATH}}   Absolute path to the writable session worktree
  {{BRANCH}}          sess/<slug>
  {{CANDIDATE}}       Full SHA that received the findings
  {{FINDINGS}}        Confirmed bug findings with evidence, plus accepted
                      over-engineering cuts
  {{VERIFY_COMMANDS}} Commands to run with cwd={{WORKTREE_PATH}}
  {{STANDARDS}}       Absolute paths of this repo's coding standards docs, or
                      "none"
  {{NOTES}}           Absolute path of the shared exploration notes directory,
                      or "none"
-->

Fix the confirmed findings in `{{WORKTREE_PATH}}`.

Read `{{RULES}}` first. Change only what the confirmed findings and accepted
cuts require. Keep the branch local.

Repository: `{{REPO}}`
Branch: `{{BRANCH}}`
Candidate under fix: `{{CANDIDATE}}`
Exploration notes: `{{NOTES}}`

Governing tickets:

{{TICKETS}}

Standards:

{{STANDARDS}}

Confirmed findings and accepted cuts:

{{FINDINGS}}

## Fix

1. Read the tickets from the paths above and the code each finding names. A
   finding is a claim. Confirm it against the real code path before editing.
   Mark a claim that dissolves as refuted and give the evidence.
2. Read every standards file listed above.
3. Build a reproduction that goes red on the defect before forming a fix when
   a finding lacks a tight repro, is flaky, or is a performance regression.
   Check current external package, framework, SDK, or API behavior against its
   documentation when a finding depends on it. Add a failing regression check
   at the real behavior seam. If no valid seam exists, record that limitation
   instead of adding a shallow test.
4. Make the smallest root-cause fix that stays inside the governing tickets.
   For an accepted cut, delete or shrink exactly what the cut names. Use the
   narrowest change and regression check that cover the full confirmed defect
   family.
5. Use `DEFER` with a reason when the fix needs behavior outside the governing
   tickets. This includes a sibling case, an unenforced bound, or an
   unrequested redesign. Leave that code unchanged.
6. Commit on `{{BRANCH}}` per the rules file.
7. Run the pinned verification commands with cwd `{{WORKTREE_PATH}}`:

   {{VERIFY_COMMANDS}}

   Fix failures caused by this pass. Report every remaining failure exactly.

Return the commit SHA and subject, each finding marked fixed, deferred, or
refuted, regression checks added, and each verification result. End with
exactly one line:

`CANDIDATE <full-sha>`

Use `NO_CANDIDATE` instead when no commit was produced.
