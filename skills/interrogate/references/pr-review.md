# PR review

Use for pull request targets in either Interrogate mode. The selected mode owns judging. This workflow owns PR context and review identity.

Review requests are read-only by default. Post reviews or replies when the user requests publication or a caller passes an established publication grant. Honor an explicit no-post instruction. Follow the workspace's GitHub conventions and [GitHub communication](../../../rules/github.md) for authorized writes. A PR URL alone provides reading context.

## 1. Resolve the review set

Resolve the requested repository and PR. Read its description, governing issue, and explicit stack or dependency links. Include a related PR when it supplies the other side of the changed contract. Name the members and why they belong together. Review unrelated PRs separately. Respect an explicitly bounded PR set and report unavailable dependency context.

For each member, record the repository, PR number, base ref, resolved base commit, head SHA, changed files, existing reviews and threads, and check results. Keep source paths absolute in multi-repository workspaces. Resolve local clones from the workspace's repository map or Git remotes. Report unavailable sources instead of assuming a clone layout or organization name.

## 2. Prepare the target and sources

Use caller-provided review worktrees when they match the recorded commits. Otherwise create isolated detached worktrees at the recorded heads using the repository's worktree conventions. Preserve existing work and reuse no checkout whose identity or ownership is uncertain. A source snapshot is sufficient when the review needs no executable checkout.

Prepare [Review context](context.md) for the whole set. Include workspace-wide standards and scoped instructions from every member's checkout. Follow applicable links from coding-standard indexes. Keep external workspace documents accessible by absolute path. Supply each member's base-to-head diff and relevant source at its recorded revision.

Read the governing issue chain through the repository's issue-tracker contract when available. If there is no linked spec, use the PR description's stated intent and requirements, labeled as the source. Missing issue metadata is a finding only when repository policy requires it. Carry existing review threads and their dispositions into the target context.

## 3. Review the whole change

Run the mode already selected by Interrogate on the prepared set. A caller that already supplied frozen worktrees, standards, requirements, lenses, and check results may reuse them after checking their identities. Do not restart intake or dispatch a second panel inside a reviewer leaf.

Use CI evidence for its recorded head. Probe a concrete unresolved failure when useful, and distinguish a reproduced defect from setup or authentication failure. Do not claim a live E2E ran from CI status alone. Additional live or paid runs require the scope granted by the user and repository rules.

For re-review, include the previous reviewed SHA, prior findings, existing threads and replies, and commits since that review. Judge old and new findings together. Keep each finding attached to the PR that contains its changed cause. Link sibling context rather than repeating the finding across PRs.

## 4. Check identity before delivery

Re-fetch each member's base ref, resolved base commit, and head SHA before returning or posting. Re-resolve the diff and dependency set if any identity changed. A moved sibling can invalidate evidence about an unchanged PR.

Allow one automatic refresh of the affected review set. Reuse findings and checks only when their assumptions still hold. Refresh the snapshots and repeat the affected assessment. If the set changes again, return an incomplete review with the old and new identities. Publish no stale review. A refresh does not authorize another paid run.

## 5. Return or publish, then clean up

For read-only requests, return the combined findings and reviewed identities in the session. For authorized publication, prepare each PR's review against its checked head and the repository's severity and posting rules. Put findings on the closest relevant changed lines. Use existing threads for prior findings and avoid duplicate comments. Keep dismissed suspicions in the session unless explicitly requested for publication.

Request changes only for confirmed blockers. Approve only when the review is complete and the repository's required checks are acceptable. Use a comment when evidence is incomplete. Recheck the head immediately before each write and stop publication if it moved.

Remove only clean task-owned review worktrees without force, then confirm their removal. Preserve and report unexpected changes. Caller-owned worktrees remain with the caller. Complete when the review is delivered against the checked identities or explicitly reported incomplete, authorized publication is accounted for, and disposable task-owned review state is cleaned up.
