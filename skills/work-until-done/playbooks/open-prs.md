### Open ready pull requests

**You own publication. Publish only the cleared integration SHA, stop at ready
pull requests, and leave the merge to a human.**

#### 8. Publish pull requests

Run `../prompts/pr.md` through the selected delegation preset once per affected
repo from its integration worktree. Give it the Config block's `github_voice`
sources and `ref_form`, the exact cleared candidate SHA, and:

- all issues resolved in that repo
- every distinct parent spec
- verification evidence and confirmed Warnings
- the session mode, and for a `gate-clean` repo the disclosure in
  `fast-lane.md`
- every fixed, deferred, or refuted finding
- every split scope with its follow-up issue and omitted residue

The PR author fetches `origin/main` and publishes only when HEAD still equals
the cleared candidate and contains that base. `STALE` returns the repo to step
7. Record `NO_PR` as a blocker and retry only after its cause changes. The PR
author does not merge, rewrite, repair, or babysit the branch.

After all repo pull requests exist, add sibling links and cross-repo deploy
order to each body. Comment the relevant pull request URL on each session issue
with the attribution callout the voice sources require. Preserve all issue
labels.

Complete step 8 when every affected repo has a recorded pull request URL, all
bodies contain required issue and spec references, and session issues link back
to their pull requests.

#### 9. Finish

Leave integration worktrees and state under `.workspaces/<slug>/` for human
review and follow-up.

Complete the session only when every planned issue is implemented and every
affected repo has a verified, non-draft pull request ready for human review. A
blocker leaves the session incomplete and stays recorded in `STATE.md`.

**Reply:** pull request URLs and verification status; findings fixed, deferred,
and refuted; each scope's convergence table and rounds used; every split scope
with its residue issue; proposed rules from `SESSION_NOTES.md`.
