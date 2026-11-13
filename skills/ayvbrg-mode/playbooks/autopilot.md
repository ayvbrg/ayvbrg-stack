### Autopilot

Execute or resume a local request or plan through verified delivery. `dispatch plan <plan-id>` and `implement <plan-id>` select this mode. Ordinary implementation can run its task playbook directly.

1. **Execute the selected scope.** Use [Execute a local plan](../references/execute-plan.md). A settled spec and ticket graph use Implement spec; an actionable draft uses its matching task playbook. Preserve the stopping point from the request.
2. **Verify the patch.** Follow [Autopilot verification](../references/autopilot-verification.md). Run a full independent swarm at code-ready and a fresh single verifier for minor follow-up changes. Escalate substantial changes to a full swarm.
3. **Resolve findings.** Return proven defects to the owner with regression evidence. Recheck the changed behavior and affected callers at the new head.
4. **Review the completed scope.** After all scoped tickets and changes are integrated and verified, the coordinator runs [Review loop](review-loop.md) at `panel` depth against the complete result, original intent, spec, and ticket requirements. Ticket reviews and Swarm verification do not replace this final gate. An incomplete or unresolved review keeps Autopilot unfinished.
5. **Deliver and record.** Record the approved revisions, checks, loop verdict, and PR or local result. Continue ready phases while preserving the final whole-scope gate. Plain Autopilot delivers ready PRs when publication is in scope; full mode owns requested merging and stack mode leaves landing to the user. Use [Autopilot runtime](../references/autopilot-runtime.md) for host-specific PR waits.

**Reply:** completed scope, verification, delivered artifacts or PRs, and any remaining dependency.
