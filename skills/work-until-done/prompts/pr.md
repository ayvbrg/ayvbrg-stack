<!--
Placeholders:
  {{RULES}}             Absolute path of prompts/RULES.md
  {{SCRATCH}}           Absolute path of an empty directory the orchestrator
                        created with mktemp -d outside every worktree
  {{REPO}}              Repository name
  {{WORKTREE_PATH}}     Absolute path to the integration worktree
  {{BRANCH}}            sess/<slug>
  {{REVIEWED_SHA}}      Full integration SHA the review and gate passed on
  {{ISSUES}}            Issues resolved in this repo, with refs, titles, URLs,
                        or "none" for a spec-only session
  {{SPECS}}             Distinct parent specs used by this PR, or "none"
  {{GITHUB_VOICE}}      Absolute paths from the Config block's github_voice row
  {{REF_FORM}}          Closing keyword and cross-repo reference form
  {{VERIFICATION}}      Final verification commands and results
  {{REVIEW_NOTES}}      Confirmed findings with their dispositions: fixed with
                        SHA, refuted with evidence, or deferred with reason,
                        plus every confirmed Warning
-->

Publish the reviewed branch in `{{WORKTREE_PATH}}` as a ready pull request for
`{{REPO}}`.

Read `{{RULES}}` first. You own publication of this SHA only. When preflight
fails, return its status without repairing, rewriting, or merging the branch.

Branch: `{{BRANCH}}`
Reviewed SHA: `{{REVIEWED_SHA}}`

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
   equals `{{REVIEWED_SHA}}`. Return `NO_PR candidate changed` when any check
   fails.
2. Fetch `origin/main`. Confirm it is an ancestor of `{{REVIEWED_SHA}}`.
   Return `STALE <full-origin-main-sha>` when it is not. Leave the branch
   unchanged.
3. Inspect the branch:

   `git log origin/main..HEAD --oneline`

   `git diff origin/main...HEAD --stat`

## Publish

1. Run the `commit-push` publish operation with these caller constraints: the
   tree is already committed and reviewed, publish only `{{REVIEWED_SHA}}`,
   use a normal push, and return `NO_PR push rejected` instead of repairing,
   rebasing, rewriting, or force-pushing a rejected branch.
2. Within that operation, update the open pull request for this branch or
   create a non-draft one. Write a title for the full branch that follows the
   repository's live title convention, without the `RALPH:` prefix.
   Use the repository pull request template when present. Otherwise use
   `Summary`, `Verification`, and `Risks`.
3. Open the body with the problem and solution. Include only implementation
   details a reviewer needs, then include:

   - one short result per listed issue, or per spec section for a spec-only
     session
   - the closing keyword for same-repo issues and specs, and the cross-repo
     reference form for the rest:

     {{REF_FORM}}
   - sibling pull requests, deploy order, migrations, infra, env, and flags
     when relevant
   - the final verification evidence
   - confirmed Warnings and deferred findings as known limitations
   - the authorship callout the voice sources require

Return the pull request URL. End with exactly one line:

`PR <url>`

Use the exact `STALE` or `NO_PR` line from preflight when publication stops.
