# Session pickup

Reconstruct the current work state and resume from it. Use for "take over this", "resume this conversation", "continue from <transcript path>", "pick up where X left off", a cloud-agent URL handoff, or a branch supplied for continuation.

1. **Read the handoff.** Start with available conversation context and the supplied document from [handoff](../../handoff/SKILL.md), trail, or branch. Follow references relevant to the remaining work. A handoff does not authorize a transcript search. If the user explicitly requests recall or history retrieval, follow [Transcripts](../../../rules/transcripts.md). Read authorized metadata and last messages before decision points, and include the access boundaries in any delegated history search.
2. **Confirm the current state.** Check the repository, branch, worktree, commits, open tasks, decisions, and applicable task boundaries against the handoff. Compare completed work with the original goal and any referenced tracker spec or tickets. Identify changes since the handoff and name the remaining work.
   Reconcile any recorded active workers before resuming their work or launching replacements.
3. **Assess inherited evidence.** Inspect referenced results and their relation to the current code and goal. Distinguish demonstrated behavior from a prior agent's unsupported claim. Investigate missing or conflicting evidence needed to establish the resume point. Carry unresolved verification needs into the next workflow; preserve completed work and evidence that still applies.
4. **Resume the matching workflow.** Route the remaining work through [Playbooks](../SKILL.md#playbooks). Continue execution, return a finished recommendation, reassess a prior conclusion, or investigate a failed run, according to the user's request. Pass the current state, accepted findings, remaining scope, and verification gaps. The selected workflow owns further verification and completion. If nothing remains, report the established outcome and supporting evidence.

Pickup is complete when the resume point is established and the remaining work has an execution route, or the requested outcome is already complete. Selecting a route is not a reason to end a request to continue working.

**Reply:** where the prior agent stopped, what evidence was retained or rechecked, the resume point, and the outcome of the continued work or its exact blocker.
