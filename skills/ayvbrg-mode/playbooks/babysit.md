### Babysit

**Drive one pull request to merge-ready.** "Check on PR X", "get it green", "address the review comments", "anything outstanding on this". Never triggered by merely opening a pull request.

1. Take the complete pull request URL. Without one, ask for it and stop. Everything else resolves from that boundary.
2. Call the Skill tool with `babysit` and follow it end to end. It owns the checkout, the polling loop, the fix-and-reply cycle, the publication blockers, and the completion bar. Do not restate its steps here or hold a second copy of its blocking list.
3. Hold a skeptical posture toward every automated finding. Review bots catch real bugs and also file non-issues, so assess each on its merits and refute the rest in their original thread with the evidence that breaks the failure chain. Churning code to satisfy a false positive is the failure mode here.
4. Send a human change request that conflicts with the pull request's intent, or expands its scope, to the user rather than resolving it unilaterally.
5. Fix each confirmed finding at its cause, per **principle-fix-root-causes**, and add the regression check at a real behavior seam.
6. Leave merge, close, draft state, and auto-merge to the user. Each needs its own explicit request.

**Reply.** The pull request URL, the latest head SHA, check status, what you fixed and what you refuted with the evidence for each, your verification, and any remaining blocker.
