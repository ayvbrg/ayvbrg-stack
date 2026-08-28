<!--
Placeholders:
  {{RULES}}             Absolute path of RULES.md
  {{SCRATCH}}           Absolute path of an empty directory the orchestrator
                        created with mktemp -d outside every worktree
  {{REPO}}              Repository name
  {{WORKTREE_PATH}}     Absolute path to the session worktree
  {{BRANCH}}            sess/<slug>
  {{REVIEWED_SHA}}      Full session SHA the review and checks passed on
  {{TICKETS}}           Tickets resolved in this repo, with refs, titles, URLs,
                        or "none" for a spec-only session
  {{SPECS}}             Distinct parent specs used by this PR, or "none"
  {{GITHUB_VOICE}}      Absolute paths of the GitHub voice docs
                        (docs/agents/github.md and/or ~/.agents/rules/github.md)
  {{REF_FORM}}          Closing keyword and cross-repo reference form
  {{VERIFICATION}}      Final verification commands and results
  {{REVIEW_NOTES}}      Confirmed findings with their dispositions: fixed with
                        SHA, refuted with evidence, or deferred with reason,
                        plus every confirmed Warning and every accepted cut
-->

Open a ready pull request for `{{REPO}}`.

Read `{{RULES}}` first. You own publication of this SHA only. When preflight
fails, return its status and leave the branch as-is.

Branch: `{{BRANCH}}`
Reviewed SHA: `{{REVIEWED_SHA}}`

Tickets:

{{TICKETS}}

Parent specs:

{{SPECS}}

Final verification:

{{VERIFICATION}}

Review notes:

{{REVIEW_NOTES}}

Read these first. They own the title, description, authorship, and attribution
rules:

{{GITHUB_VOICE}}

Call the Skill tool with `technical-writing` before drafting the body.
Call the Skill tool with `unslop` after drafting the body.
Call the Skill tool with `commit-push` and use its publish operation after preflight. Open the pull request ready, never as a draft.

## Preflight

1. Confirm the current branch is `{{BRANCH}}`, the worktree is clean, and HEAD
   equals `{{REVIEWED_SHA}}`. Return `NO_PR candidate changed` when any check
   fails.
2. Inspect the branch:

   `git log origin/main..HEAD --oneline`

   `git diff origin/main...HEAD --stat`

## Publish

1. Push `{{REVIEWED_SHA}}` with a normal push. On a rejected push, return
   `NO_PR push rejected`.
2. Open the pull request ready with the title and body. Write a title for the full branch that follows the repository's
   live title convention, without the `RALPH:` prefix. Use the repository
   pull request template when present. Otherwise use `Why`, `Scope`,
   `Tradeoffs`, `Blast Radius`, and `Verification`. Omit empty sections.
3. Open the body with the problem and solution. Include only implementation
   details a reviewer needs, then include:

   - one short result per listed ticket, or per spec section for a spec-only
     session
   - the closing keyword for same-repo tickets and specs, and the cross-repo
     reference form for the rest:

     {{REF_FORM}}
   - sibling pull requests, deploy order, migrations, infra, env, and flags
     when relevant
   - the final verification evidence
   - confirmed Warnings, deferred findings, and accepted cuts as known
     limitations
   - the authorship callout the voice sources require

Return the pull request URL. End with exactly one line:

`PR <url>`

Use `NO_PR <reason>` when publication stops.
