### Review each finished repo

**You own the one review this branch gets. Run it on the exact tree that will
be published, fix what it confirms, and gate the fix.**

#### 6. Review the integrated branch

Start a repo's review once every scope in it is `merged` or `blocked` and at
least one is `merged`.

1. Fetch `origin/main`. When it is not an ancestor of the integration HEAD,
   merge it in the integration worktree, resolve conflicts as in step 5, and
   run the step 4 gate.
2. Record the full `origin/main` SHA as base and the integration HEAD as
   candidate. Write `git diff --no-ext-diff <base>..<candidate>` to
   `.workspaces/<slug>/inputs/diff-<repo>-<from7>..<to7>.patch`.
3. Dispatch two fresh reviewers together on the judgment and prose models in
   `~/.agents/skills/MODELS.md`, using `../prompts/review.md` and identical
   inputs: the read-only worktree path, base, candidate, patch path,
   standards path, every scope merged into the repo with its inputs files, and
   the other repos' integration worktrees. Withhold the implementers' reports
   and the gate evidence. Accept a verdict only when it names the candidate
   SHA.
4. Triage both reports yourself. Settle provenance first with
   `git diff <base>..<candidate> -- <file>`. A finding starts at a changed
   cause and ends at a wrong outcome; a defect present at base belongs to its
   own ticket. Reproduce against the current tree. Merge duplicates by failure
   chain and record each finding's disposition and evidence.
5. When any Critical is confirmed, dispatch one fresh fixer with
   `../prompts/fix.md` carrying every confirmed finding and the integration
   worktree as its target, then run the step 4 gate on the returned SHA. Fixed
   findings are not reviewed again; the gate is the check. The fixer rule from
   step 4 applies.
6. Record the reviewed SHA and mark the repo `reviewed`. Record every
   finding with its disposition for the pull request body. A repo whose fixer
   left the gate failing is `blocked` with its open findings.

**Complete when:** every affected repo has a reviewed SHA against the current
`origin/main`, or a recorded blocker.
