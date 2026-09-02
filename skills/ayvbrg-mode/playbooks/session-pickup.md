# Session pickup

**You own the resume point. Read the prior trail, don't redo it.** For "take over this", "resume this conversation", "continue from <transcript path>", "you're taking over", "pick up where X left off", a cloud-agent URL handoff, or a pushed branch you're meant to continue.


1. Resolve the prior trail through `~/.agents/rules/transcripts.md`, scoped to the active workspace, or from the supplied URL or branch. Read the metadata and last messages first, then scan decision points. Reduce a long transcript through a delegate.
2. Reconstruct the branch, worktree, landed commits, open tasks, and decisions from the trail.
3. Compare shipped work with the plan and name the resume point. Do not redo completed work.
4. Route the remaining work to the matching playbook and pick the verdict: continue the execution, ship a finished recommendation, ratify or override a prior conclusion, or postmortem a failed run. The pickup playbook ends here; the routed playbook owns the rest.
5. Verify the inherited claims against the original goal on the real artifact (the **principle-prove-it-works** skill). A passing prior self-report is not the proof.

**Reply:** where the prior agent stopped, what you inherited vs redid (ideally nothing redone), the resume point, and the outcome.
