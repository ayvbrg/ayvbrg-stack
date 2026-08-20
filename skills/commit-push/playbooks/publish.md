# Publish

Publish the intended branch and leave an accurate open pull request.

Read `~/.agents/skills/GITHUB.md` before the first GitHub write.

1. Confirm `gh auth status`, the remote repository, target base, and a
   non-default current branch. Inspect the full branch diff and commit list
   against the base.
2. When intended changes remain uncommitted, run the commit playbook first.
   Require a clean tree apart from preserved out-of-scope changes that cannot
   enter the publication.
3. Run the repository gate for the full branch. Record any check that cannot
   run.
4. Fetch the target base and inspect any pull request already tied to the
   branch. Rebase an unpublished branch onto the latest base. Follow the
   repository's published-branch policy for an existing pull request.
5. For an existing pull request, verify the checked-out branch's upstream is
   its writable head repository and push to that upstream. For a new pull
   request, use `origin` unless the repository instructions name another
   publication remote. Never guess across a fork. Use `--force-with-lease`
   only after an intentional rewrite and explicit authorization to force-push.
   Stop on authentication, permission, protected-branch, or remote rejection.
6. Build the title and body from the user's intent, governing issues, current
   diff, dependencies, review history, and verification. Use the repository
   template and the GitHub communication contract. Remove placeholders and
   stale claims.
7. Create or update the pull request through a body file created by `mktemp`.
   Preserve an existing draft state. Create a draft only when the user asked
   for one.
8. Re-read the pull request URL, head SHA, title, and body from GitHub. Confirm
   the published head equals the reviewed local head.

Complete when the remote branch matches the reviewed local head and the open
pull request accurately describes it. Return the pull request URL and full
head SHA. Do not merge or begin monitoring unless the user separately asked
for those actions.
