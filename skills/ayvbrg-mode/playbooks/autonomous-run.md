### Autonomous run

**You own the exit condition. Define done, then drive to it without stopping.**

1. State the exit condition as a checkable predicate before the first iteration (tests green, repro fixed, all N PRs merged, pixel-diff zero).
2. Pick the wake mechanism using the current harness's supported loop or scheduled-wake mechanism. An event to watch (CI, a merge, a ref advancing) gets a watcher subagent that wakes you on the event, with a long time-based heartbeat as fallback. No event gets a fixed-interval heartbeat sized to when the result is worth re-checking. In Codex, an explicitly requested durable autonomous objective uses `/goal <objective>` (or the native goal tool), with the exit condition from step 1. `/goal` inspects status; `/goal pause`, `/goal resume`, and `/goal clear` control the objective. Do not create a goal for ordinary tasks without an explicit request. Use the app automation tool for scheduled wakes. See [Codex goals](https://learn.chatgpt.com/use-cases/follow-goals). Without persistent wake support, run attached and report that execution ends with the session. Do not represent an in-session wait as a scheduled wake.
3. Each iteration makes the smallest change the evidence justifies, verifies it against the predicate, commits if it advanced, discards changes that didn't help. Belt-and-suspenders that "might help" gets reverted, not left to ride.
   Sequence the work via the **sequence-verifiable-units** principle skill, verifying each unit before the next instead of batching checks at the end.
4. Mid-run discoveries are yours. Address broken skills, related bugs, flaky verifiers, review noise, tooling failures, orphaned follow-ups, and fixable drift yourself via ayvbrg-mode. Put out-of-band fixes in their own PR. Do not park reversible work for the human or use the host's question tool. Surface only irreversible actions, genuine product or preference calls no experiment can settle, or a real dead end. Keep the predicate as the main drive, and return to it after each side fix.
5. Checkpoint every iteration via the **show-me-your-work** skill, a row for what changed and whether the predicate moved.
6. Stop when the predicate is met. A plateau is not a stop, so keep going and pivot your approach to push past it. Surface a genuine dead end rather than spinning, and never relax the predicate to declare victory.

**Reply:** the exit condition, iterations run, what landed, what was discarded, final predicate state.
