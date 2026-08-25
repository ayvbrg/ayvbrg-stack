### Autonomous run

**You own the exit condition. Define done, then drive to it without stopping.** "Run until done", "going to bed", "trust it when I'm back", "loop until X".

1. State the exit condition as a checkable predicate before the first iteration. Tests green, the repro fixed, all N pull requests merged, the pixel diff at zero. A vague goal stalls the run, and a predicate is what lets you stop.
2. Pick the wake mechanism before the first iteration too. An event you can watch gets a watcher subagent that wakes you when it fires, with a long time-based heartbeat behind it as the fallback. CI finishing, a pull request merging, and a ref advancing are the usual ones. No event to watch gets a fixed-interval heartbeat sized to when the result is worth re-checking. The loop command belongs to your client rather than to this repo, and `/loop` is what Claude Code and Cursor call it.
3. Each iteration makes the smallest change the evidence justifies, verifies it against the predicate, commits what advanced, and discards what did not. A belt-and-suspenders change that might help gets reverted rather than left to ride. Sequence the work per **principle-sequence-verifiable-units**, verifying each unit before starting the next rather than batching the checks at the end.
4. Mid-run discoveries are yours to fix. A broken skill, a related bug, a flaky verifier, review noise, a tooling failure, an orphaned follow-up, and fixable drift all get handled by you through this mode, and an out-of-band fix goes in its own pull request. Reversible work never gets parked for the human. Surface the irreversible actions this mode's Autonomy section already names, a product or preference call no experiment settles, and a real dead end. Return to the predicate after each side fix.
5. Call the Skill tool with `show-me-your-work` and checkpoint every iteration through it, one row for what changed and whether the predicate moved. A run with no trail can be neither audited nor resumed.
6. Stop when the predicate is met. A plateau is not a stop, so pivot the approach and push past it. Surface a genuine dead end rather than spinning, and never relax the predicate to declare victory.

**Reply.** The exit condition, the iterations run, what landed, what you discarded, and the final state of the predicate.
