### Open ready pull requests

**You own publication. Publish only the reviewed SHA, stop at ready pull
requests, and leave the merge to a human.**

#### 7. Publish

When the Config block records `publish: branch`, record each repo's
integration branch and reviewed SHA and continue at step 8.

Otherwise run `../prompts/pr.md` once per `reviewed` repo from its integration
worktree. Give it the Config block's `github_voice` sources and `ref_form`, the
reviewed SHA, and:

- every issue resolved in that repo, or `none` for a spec-only session
- every distinct spec
- the final verification evidence
- every confirmed Warning and every fixed, refuted, or deferred finding

The PR author fetches `origin/main` and publishes only when HEAD still equals
the reviewed SHA and contains that base. On `STALE`, merge `origin/main` in the
integration worktree, resolve conflicts as in step 5, run the step 4 gate,
record the new SHA as reviewed, and dispatch the PR author again. Record
`NO_PR` as a blocker and retry only after its cause changes. The PR author does
not merge, rewrite, repair, or babysit the branch.

After all repo pull requests exist, add sibling links and cross-repo deploy
order to each body. Comment the relevant pull request URL on each session
issue with the attribution callout the voice sources require. Preserve all
issue labels.

Complete step 7 when every `reviewed` repo has a recorded pull request URL, all
bodies contain required issue and spec references, and session issues link
back to their pull requests.

#### 8. Finish

Leave integration worktrees, blocked scope worktrees, and state under
`.workspaces/<slug>/` for human review and follow-up.

The session is complete when every scope is merged and every affected repo
has a verified, non-draft pull request, or its integration branch under
`publish: branch`. A blocker leaves the session incomplete and stays recorded
in `STATE.md`.

**Reply:** pull request URLs or branch names with verification status;
findings fixed, refuted, and deferred; every blocked scope or repo with its
evidence.
