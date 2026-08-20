### Babysit

**Drive one pull request to merge-ready.** "Check on PR X", "get it green", "address the review comments", "anything outstanding on this". Never triggered by merely opening a pull request.

The **babysit** skill owns the checkout, the polling loop, and the completion bar. This playbook is the posture you hold while it runs.

1. Take the complete pull request URL. Without one, ask for it and stop. Everything else resolves from that boundary.
2. Read `~/.agents/GITHUB.md` before the first GitHub write, and read every existing thread and its replies before deciding what is new. GitHub is the review-history source, not your memory of it.
3. Verify every automated finding against the checked-out source. Review bots catch real bugs and also file non-issues. Assess each on its merits, fix the real ones, and refute the rest in their original thread with the evidence that breaks the failure chain. Churning code to satisfy a false positive is the failure mode here.
4. Accept a human change request unless it conflicts with the pull request's intent or expands scope. That conflict goes to the user rather than being resolved unilaterally.
5. Add a regression check at a real behavior seam for each confirmed bug, per **principle-fix-root-causes**. A deleted test, a new skip, a weakened assertion, or an unrelated edit blocks publication.
6. Run the repository gate for the affected area and inspect the diff yourself before pushing.
7. Reply in each original thread with the fix SHA and the verification command. Post one consolidated update rather than a comment per commit, and stay quiet when polling found no change.
8. Update the pull request description when the scope, verification, risks, or review history changed. `GITHUB.md` owns the Review history format.
9. Treat an infrastructure failure as a flake only with evidence.
10. Stop and ask when authentication fails, a human request changes product intent, the same finding survives two complete fixes, or progress needs an irreversible action nobody authorized.

Complete when required checks are green on the latest head, the branch is mergeable, and no finding is unresolved. Never merge, close, change draft state, or enable auto-merge.

**Reply:** the pull request URL, the latest head SHA, check status, what you fixed and what you refuted with the evidence for each, your verification, and any remaining blocker.
