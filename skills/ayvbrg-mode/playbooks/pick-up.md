### Pick up

**You are continuing someone else's in-flight work.** A handoff document, a session branch, a `.workspaces` directory, a `STATE.md`, or a pull request another agent left mid-review.

The handoff is a claim about the world, not the world. Half the time the tree has moved since it was written.

1. Read the handoff or state file in full first, then verify it against the repository before acting on any of it. Resolve the branch, the worktree, and the head SHA it names. A path that no longer exists or a SHA that is no longer the head tells you how stale the rest is.
2. Inspect the actual state. `git status`, the diff against the base, the commit log since the branch point, and what is uncommitted. Reconcile that against what the document says. Report the differences rather than assuming the document wins.
3. Separate what the previous agent verified from what it believed. An unverified claim carried forward becomes a fact nobody checked, and it is the most expensive thing a handoff can hand you.
4. Re-run the gate before you add anything. You need to know whether you inherited a green tree or a broken one, because otherwise the first failure you see will look like yours.
5. Preserve uncommitted work and inspect it as a possible unfinished fix before you check out anything over it.
6. Route the remaining work to its own playbook. Picking up is the entry, not the plan.
7. When the work is a `work-until-done` session, resume through that skill rather than around it. `STATE.md` carries the recorded mode and the claims, and a resume that ignores it can silently downgrade what a candidate passed through.
8. When the previous agent's decisions look wrong, say so with the evidence and pick a direction. Inheriting a bad decision silently is how it survives to production.

**Reply:** what you inherited, what the document got wrong about the current state, the gate result before your changes, and where you are taking it.
