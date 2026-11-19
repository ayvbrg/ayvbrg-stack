### Autonomous run

**You own the exit condition. Define done, then drive to it without stopping.**

1. State the exit condition as a checkable predicate before the first iteration (tests green, repro fixed, all N PRs merged, pixel-diff zero).
2. Pick the current harness's supported wake mechanism. In T3, use [native PR watches](#t3-pr-watches) for PRs, [delegate completion events](../../delegate/references/t3-code.md#collect-and-release) for child tasks, and `schedule_task` for requested recurring work outside PR and delegate waits. Use a supported native watcher for other events. In Codex, use `/goal <objective>` or its native goal tool for an explicitly requested durable objective and the app automation tool for scheduled wakes. See [Codex goals](https://learn.chatgpt.com/use-cases/follow-goals). Without persistent wake support, run attached and report that execution ends with the session.
3. Each iteration makes the smallest change the evidence justifies, verifies it against the predicate, commits if it advanced, discards changes that didn't help. Belt-and-suspenders that "might help" gets reverted, not left to ride.
   Sequence the work via the **sequence-verifiable-units** principle skill, verifying each unit before the next instead of batching checks at the end.
4. Mid-run discoveries are yours. Address broken skills, related bugs, flaky verifiers, review noise, tooling failures, orphaned follow-ups, and fixable drift yourself via ayvbrg-mode. Put out-of-band fixes in their own PR. Do not park reversible work for the human or use the host's question tool. Surface only irreversible actions, genuine product or preference calls no experiment can settle, or a real dead end. Keep the predicate as the main drive, and return to it after each side fix.
5. Checkpoint every iteration via the **show-me-your-work** skill, a row for what changed and whether the predicate moved.
6. Stop when the predicate is met. A plateau is not a stop, so keep going and pivot your approach to push past it. Surface a genuine dead end rather than spinning, and never relax the predicate to declare victory.

**Reply:** the exit condition, iterations run, what landed, what was discarded, final predicate state.

#### T3 PR watches

For requested monitoring or requested work waiting on checks or reviews, finish branch updates and pushes. The root calls `watch_pull_request` and yields. Children return the PR URL, head, checks, and reviews. On wake, re-read the PR and verify its branch and head. For a delegated PR, continue in the released owner's checkout or bind a follow-up task to the verified head. Re-arm the watch after a later push when another wait remains. Before final handoff, call `unwatch_pull_request` for each active watch. Use native events for these waits.
