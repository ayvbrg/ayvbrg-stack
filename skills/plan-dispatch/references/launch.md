# Launch a worker

The coordinator launches a separate session; that worker runs `plan-dispatch` and owns its leaf agents. Ordinary implementation requests do not authorize creating app tasks. Require the user's request for a new worker session, or their explicit standing authorization for this plan-dispatch workflow.

1. Read `plan-spec`, its session-ownership reference, the selected plan and approved ticket graph. Require settled decisions, valid dependencies, `implement`, and explicit delivery gates. Resolve missing tickets through `to-tickets` only when requested. Return decision gaps to the human.
2. Inspect the existing assignment and live worker before any launch. Resume an existing worker instead of duplicating it. Unknown or queued launches retain their reservation until reconciled. Read the [Plan dispatcher role](../../ayvbrg-mode/references/delegates.md). Use its model and effort, or the user's explicit selection.
3. Resolve the worker runner and verify it can read and write the same absolute workspace docs. In Codex, call `list_projects` and use its exact project ID and `isGitRepository`. Use a worktree for a Git project, local otherwise, unless the user explicitly selects the saved checkout. If separate sessions or shared storage are unavailable, report that boundary. Do not silently substitute a bounded subagent for a persistent worker.
4. Reserve the selected plan with `mkdir "$PLAN/.claim"`. A failure means someone else may own it; inspect the assignment instead of launching. Record `assignment` in `plan.md` with launch ID from `uuidgen`, coordinator ID, requested model and effort, launch state `launching`, and timestamp. Write initial Delivery gates in `progress.md`. Move `next/<id>/` to `open/<id>/` through plan-spec's move procedure. Only the coordinator performs this reservation and move.
5. Write an immutable launch brief in `docs/agents/handoffs/<launch-id>.md` with From, To, Date, Why and:
   - Role `worker`, launch ID, plan ID, absolute tracker and workspace paths, and coordinator inbox.
   - Approved spec and tickets, required project docs, repository worktree boundaries, and verification commands.
   - Authorized operations and targets, delivery gates, user-reserved actions, and intended model and effort.
   - Instruction to run `plan-dispatch` Execution, record progress, and return evidence through the inbox. Permit its bounded leaf delegation.
6. Call `create_thread` with that self-contained brief or its accessible path, selected project and environment, model, and thinking setting. Use a fresh session, not a fork containing the coordinator's private context. Save returned host and thread IDs in the assignment. A `clientThreadId` indicates queued setup, not a usable `threadId`. Keep it marked queued; resolve through app task discovery before calling thread-ID tools.
7. For a ready thread ID, call `wait_threads` once with that host and thread. Record an acknowledgment as running only when the worker confirms it accepted the matching assignment. A created session alone proves only launch acceptance. Report queued, running, blocked, or failed with the actual evidence, then stop. Continued monitoring needs its own user request.

The worker verifies the launch ID and assigned scope on startup, creates its own internal directory, sends an acknowledgment to the coordinator inbox, and starts Execution. It may finish while the coordinator is away.

On a definite failed launch with no possible worker, record the error, release the empty claim with `rmdir`, and restore `next/`. On a timeout or uncertain launch, keep `open/`, mark launch unknown, and reconcile before retrying. Never launch a replacement based only on elapsed time.

Other harnesses use their documented new-session tools with the same brief and receipts. These are not `delegate` leaves. Delegate's leaf and runner rules apply inside the worker. Handing off ends the coordinator's dispatch step, not the worker's acceptance or delivery obligations.
