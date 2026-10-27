### Autopilot

Execute or resume a local request or plan through verified delivery. `dispatch plan <plan-id>` and `implement <plan-id>` select this mode. Ordinary implementation can run its task playbook directly.

1. **Execute the selected scope.** Use [Execute a local plan](../references/execute-plan.md). A settled spec and ticket graph use Implement spec; an actionable draft uses its matching task playbook. Preserve the stopping point from the request.
2. **Verify the patch.** Follow [Autopilot verification](../references/autopilot-verification.md). Run a full independent swarm at code-ready and a fresh single verifier for minor follow-up changes. Escalate substantial changes to a full swarm.
3. **Resolve findings.** Return proven defects to the owner with regression evidence. Recheck the changed behavior and affected callers at the new head.
4. **Deliver and record.** Record the revision, checks, verdict, and PR or local result. Continue ready phases. Plain Autopilot delivers ready PRs when publication is in scope; full mode owns requested merging and stack mode leaves landing to the user. Use [Autopilot runtime](../references/autopilot-runtime.md) for host-specific PR waits.

**Reply:** completed scope, verification, delivered artifacts or PRs, and any remaining dependency.
