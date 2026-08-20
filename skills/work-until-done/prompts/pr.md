<!--
Placeholders:
  {{REPO}}               Repository name
  {{WORKTREE_PATH}}      Absolute path to the integration worktree
  {{BRANCH}}             sess/<slug>
  {{CLEARED_CANDIDATE}}  Full cleared integration SHA
  {{ISSUES}}             Issues resolved in this repo, with refs, titles, URLs
  {{SPECS}}              Distinct parent specs used by this PR, or "none"
  {{GITHUB_VOICE}}       Absolute paths from the Config block's github_voice row
  {{REF_FORM}}           Closing keyword and cross-repo reference form
  {{COMMIT_PREFIX}}      Commit subject prefix from the Config block
  {{VERIFICATION}}       Final verification commands and results
  {{REVIEW_NOTES}}       Stable ledger IDs with final dispositions, fix SHAs or
                         refutation evidence, confirmed Warnings, and omitted
                         residue with its follow-up issue
-->

Publish the cleared candidate from `{{WORKTREE_PATH}}` as a ready pull request
for `{{REPO}}`.

You own publication of this cleared SHA only. When preflight fails, return its
status without repairing, rewriting, or merging the branch.

Branch: `{{BRANCH}}`
Cleared candidate: `{{CLEARED_CANDIDATE}}`

Issues:

{{ISSUES}}

Parent specs:

{{SPECS}}

Final verification:

{{VERIFICATION}}

Review notes:

{{REVIEW_NOTES}}

Read these first. They own the title, description, authorship, and attribution
rules:

{{GITHUB_VOICE}}

Load `unslop` and `writing-clearly-and-concisely` before drafting the body.
Load `commit-push` and use its publish operation after preflight.

## Preflight

1. Confirm the current branch is `{{BRANCH}}`, the worktree is clean, and HEAD
   equals `{{CLEARED_CANDIDATE}}`. Return `NO_PR candidate changed` when any
   check fails.
2. Fetch `origin/main`. Confirm it is an ancestor of
   `{{CLEARED_CANDIDATE}}`. Return `STALE <full-origin-main-sha>` when it is
   not. Leave the branch unchanged.
3. Inspect the reviewed branch state:

   `git log origin/main..HEAD --oneline`

   `git diff origin/main...HEAD --stat`

## Publish

1. Run the `commit-push` publish operation with these caller constraints: the
   tree is already committed and reviewed, publish only
   `{{CLEARED_CANDIDATE}}`, use a normal push, and return `NO_PR push rejected`
   instead of repairing, rebasing, rewriting, or force-pushing a rejected
   branch.
2. Within that operation, update the open pull request for this branch or
   create a non-draft one. Write a title for the full branch that follows the
   repository's live title convention, and leave the `{{COMMIT_PREFIX}}` commit
   prefix out of it. Use the repository pull request template when present.
   Otherwise use `Summary`, `Verification`, and `Risks`.
3. Open the body with the problem and solution. Include only implementation
   details a reviewer needs, then include:

   - one short result per listed issue
   - the closing keyword for same-repo issues and specs, and the cross-repo
     reference form for the rest:

     {{REF_FORM}}
   - sibling pull requests, deploy order, migrations, infra, env, and flags
     when relevant
   - the final verification evidence
   - `Review history`, keyed by stable ledger ID, with final dispositions and
     fix SHAs or refutation evidence; omit clean rounds and reviewer transcripts
   - review notes, with `Standards`, `Spec`, and `Review` kept separate
   - confirmed Warnings, deferred findings, and omitted residue as known
     limitations
   - the authorship callout the voice sources require

Return the pull request URL. End with exactly one line:

`PR <url>`

Use the exact `STALE` or `NO_PR` line from preflight when publication stops.
