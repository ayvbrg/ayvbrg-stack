# Pause safely

Pause when the user asks to stop or suspend work, including for an editor restart or going offline. A request such as "going to bed, keep going" means continue.

## Requested pause

1. Stop at a safe boundary. Finish the current atomic step or back out of it. Never stop mid-edit in a known-broken state. Start nothing new, and cancel any nested subagents.
2. Don't cross an irreversible line to pause. No PR and no push unless you already had one out.
3. Make the work durable. Commit uncommitted edits as one clear `wip:` commit on the current branch so nothing is lost. If the tree is broken, say so in the commit body in one line.
4. Run [handoff](../../handoff/SKILL.md) to save the resume document. Include the goal, decisions, progress, verification, branch and worktree state, worker status, remaining work, and the first action on resume. Reference existing artifacts and any [show-me-your-work](../../show-me-your-work/SKILL.md) trail. The handoff skill owns the document's location and format.

The pause is complete when the work state and handoff are saved. Report the handoff path, commits made, whether the tree is clean, any remaining unsaved state, and the first action on resume. [Session pickup](session-pickup.md) consumes the handoff and routes the remaining work.
