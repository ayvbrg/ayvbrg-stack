### Full-send

**You own the task graph and the verdicts, never the code. The whole spec lands on one integration branch, and nothing merges until your swarm, which never wrote the code, has proven the integration head.**

The goal is the entire spec implemented on a single **integration branch**, with every ticket resolved the way the issue tracker closes work. The tickets are not a list of steps. They are a **task graph** with blocking relationships, so there is always a **frontier** of tickets whose blockers are done.

Start every subagent with a fresh context window, through [Delegate](../../delegate/SKILL.md). Keep communication with subagents sparse. Pass **context pointers** to the spec, tickets, exploration notes, and previous commits, and don't repeat what a pointer already holds. Run implementers in the background for maximum concurrency.

1. **Read the spec and tickets** to build the task graph.
2. **(Optional) Explore.** Use one exploration subagent on the `research` role for codebase files or external documentation the tickets need. It saves its notes as Markdown in a directory outside the repo that every later subagent can read, and you record that path in `plan.md`. Implementers then focus on implementation.
3. **Create the integration branch** from current trunk. Open no PR until every ticket is done.
4. **Spawn a fresh implementer per frontier ticket,** each in its own worktree on its own branch, on the `feature, refactoring` role. Mark the ticket `in-progress`. Each implementer:
   - confirms its worktree is based on the integration branch tip before starting, and resets onto it if not;
   - builds the ticket and runs the repo's checks for the touched paths;
   - runs the `deslop` skill and the `/no-comments` pass, so review sees finished code;
   - runs the **sol-loop** skill;
   - commits, merges the integration branch tip into its own branch, re-runs the checks, and reports its branch, head, and sol-loop ledger.
5. **Merge each finished ticket with a merger subagent** on the `merger` role. Run one merger at a time. It merges the ticket branch into the integration branch, runs the repo's checks on the result, and pushes. Then mark the ticket `done` and record its head in `plan.md`.
6. **Refill the frontier.** When a merge unblocks tickets, spawn implementers for them at once.
7. **Swarm-verify the integration head once every ticket is done.** Rebase the integration branch onto current trunk and push, so the swarm proves the base the code lands on. Open the PR ready for review, never as a draft, per `playbooks/opening-a-pr.md`, so CI runs alongside the swarm. Then fan out independent verifiers at that head SHA per the **swarm** skill. They re-run the gates, prove the load-bearing behavior live on the real surface through its control skill (such as [control-ui](../../control-ui/SKILL.md) or [control-cli](../../control-cli/SKILL.md), with the browser picked per [Browser tools](../references/browser-tools.md)) or a named driver, and audit the diff against trunk. The verdict is not clean without the live lane, or before you audit the receipts in the implementer and merger reports, because no lane trusts a claim it has not checked. A single verifier runs the same lanes at its head, the live lane included.

   Block only for a problem you can show, with a failing run at the head or a doc line the branch made wrong. A problem trunk already has doesn't block unless the branch copies it or newly reaches it. Only a bug a user would hit, a failed gate, or a wrong shipped doc blocks, and everything else goes in a follow-up.

   Fix every blocking issue in a single fresh implementer on the integration branch. A fix that adds new behavior or a redesign gets another full swarm. Any other fix gets a single verifier at the new head.
8. **You merge only what the swarm verified, tested on the trunk it lands on.** Babysit the PR to green per `playbooks/babysit.md`. Green CI alone never authorizes a merge, and only the user's grant does. Once the swarm's lanes have started, merge prep rebases onto current trunk, pushes with `git push --force-with-lease`, and waits for green CI. A rebase or conflict resolution gets a single verifier at the new head before the merge, unless the patch-id rule in `playbooks/shipping.md` shows the patch is unchanged. Then the swarm's verdict carries, and only CI and mergeability re-run.

   Right before merging, fetch trunk and ask whether its changes can affect the patch, because rebasing for every trunk move never ends. Rebase and wait for CI when the code that would land was never tested, as with a conflict, a file both sides changed, or a change to which checks run for the PR. A lockfile both sides changed needs no rebase when a frozen install passes on the merge result and the packages the PR changes resolve there as on the head, because that install tests the lockfile that would land, and a failing install means the rebase must repair it. When trunk changed a caller of the patch or something the patch depends on, such as code it calls or a dependency version, run the patch's checks on the merge result and merge on a pass. Otherwise merge. If trunk would force a third rebase past merge prep, hold and report.
9. **Hold the gates.** Anything that loosens a gate, such as a raised budget, an allowlist entry, or a skipped test, needs a verifier's proof and your fresh countersign, because the implementer is the one who wants green. A disabled or soft-failed check always comes out, because it stops guarding every case. Never give or bypass an approval the forge enforces.
10. **Close out.** Resolve each ticket the way the issue tracker closes work, and clean up every implementer worktree.

**Reply:** the integration PR, each ticket with its head and sol-loop result, the swarm verdict and its fixes, whether it merged, and parked follow-ups.
