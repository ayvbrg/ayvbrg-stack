### Autopilot

Execute or resume a local request or plan. Both `dispatch plan <plan-id>` and `implement <plan-id>` select this mode. Deliver verified ready PRs; the user retains landing.

1. **Resolve and execute the plan.** Use [Execute a local plan](../references/execute-plan.md), retaining plain mode. It uses Implement spec for a settled spec and ticket graph, once per ready PR phase, or the matching task playbook when `plan.md` is the brief. Preserve an explicit narrower delivery limit.
2. **Verify each round.** At code-ready and every changed patch, the coordinator runs [Swarm verification](../references/autopilot-verification.md). Review the exact head and reconcile it with the owner's checks before declaring delivery verified. If the coordinator wrote the patch, all verifier lanes remain independent of that implementation.
3. **Fix and re-verify.** Return every proven finding to the owner with a regression test or repro requirement. A new patch starts a new verification round. Use Shipping's lane-reuse rule only where its evidence permits.
4. **Record and deliver.** Record the PR URL, checked head, verdict, receipts, and remaining dependencies in the plan. Continue ready phases within the request's authorization. A phase waiting on an unmerged prerequisite remains blocked. Leave published plans open for Plan sync to check their delivery gate. No merge or auto-merge follows from plain Autopilot.

Interrogate runs at its applicable task and PR-opening triggers. A Swarm fix round alone does not add another Interrogate review.

**Reply:** plan path, assignment, verified revision, checks and Swarm verdict, PR URLs or blockers, and next action.
