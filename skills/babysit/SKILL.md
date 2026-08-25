---
name: babysit
description: Babysit one GitHub pull request from its URL by cloning it into a numbered .workspaces directory, monitoring checks and reviews, and fixing confirmed failures until it is ready to merge or needs user input. Never merges.
---

# Babysit a pull request

Input is one complete GitHub pull request URL. When it is missing, ask only for
the URL and stop. Read `~/.agents/rules/github.md` before the first GitHub write.

## Checkout

1. Accept only `https://github.com/<owner>/<repo>/pull/<number>`. Resolve the
   owner, repository, and number once at this boundary. Confirm `gh auth
   status`, fetch the pull request metadata, and require its canonical URL to
   match the input.
2. Use `.workspaces/pr-<number>` beneath the directory where the skill was
   invoked. Create `.workspaces` when needed.
3. When the target is absent, clone the pull request repository there with
   `gh repo clone`, enter the clone, and run `gh pr checkout <url>`.
4. When the target exists, verify its `origin` matches the same repository.
   Fetch the pull request. In a clean clone, rerun `gh pr checkout <url>` so a
   partial prior run converges on the requested head. Preserve uncommitted work
   and inspect it as a possible unfinished fix before checking out anything.
   A mismatched or unsafe target needs user input; never replace it.
5. Read every applicable `AGENTS.md` or `CLAUDE.md` and provision the clone by
   the repository's own instructions. Keep credentials and ignored environment
   files out of output and commits.

Do all inspection, editing, verification, commits, and pushes from this clone.

## Loop

1. Capture the current head SHA, base, draft status, mergeability, checks,
   reviews, inline threads, issue comments, and requested reviewers. Read every
   earlier thread and reply before deciding what is new or still open. GitHub
   is the review-history source.
2. Wait for checks and reviewers on the current head. Inspect failed logs and
   collect unresolved feedback. Stay quiet when nothing changed.
3. Verify every automated finding against the checked-out source. Accept a
   human change request unless it conflicts with the pull request intent or
   expands scope; take that conflict to the user. Refute false positives in
   their original threads with evidence.
4. Bring in the latest base when the repository requires it or the pull
   request conflicts. Follow the repository's published-branch policy and call
   the Skill tool with `resolving-merge-conflicts` for a conflict. Fix the confirmed finding set in
   the clone. Load the owning diagnostic, current documentation, design, or
   domain skill when its trigger fires. Add a regression check at the real
   behavior seam for each bug when a valid seam exists. Preserve existing
   tests.
5. Run the repository gate for the affected area. Inspect the diff and test
   changes yourself. A deleted test, new skip, weakened assertion, secret, or
   unrelated edit blocks publication.
6. Call the Skill tool with `commit-push` to commit the intended fix and update the existing pull
   request. Push normally. A history rewrite requires explicit force-push
   authorization. Record the new head SHA.
7. Reply in each original thread with the fix SHA and verification command.
   Update the pull request description when the scope, verification, or risks
   changed. Post one consolidated update, not a comment per commit.
8. Start the loop again against the new head. Re-read the complete review
   history so an old resolved finding is not reported as new.

Treat an infrastructure failure as a flake only with evidence. Stop and ask
for user input when authentication or permissions fail, a human request changes
product intent, the same finding survives two complete fixes, or safe progress
requires an irreversible action the user did not authorize.

## Completion

Complete when required checks and repository review bots are green on the
latest head, the branch is mergeable against its base, and no unresolved
finding remains. Post nothing merely to announce that polling found no change.

Return the pull request URL, latest head SHA, checks, fixes and refutations,
verification, and any remaining blocker. Leave `.workspaces/pr-<number>` in
place for follow-up. Never merge, close, change draft state, or enable
auto-merge.
