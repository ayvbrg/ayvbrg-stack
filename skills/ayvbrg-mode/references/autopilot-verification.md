# Autopilot verification

Plain, full, and stack Autopilot share this procedure. Orchestrate scales verification to its units. The selected playbook owns delivery.

Run a full independent [Swarm](../../swarm/SKILL.md) once at the code-ready head. Run another full swarm for new behavior, a redesign, or a large new diff. A rebase, conflict resolution, or minor fix gets one fresh verifier at the new head. Every new head needs its own required checks.

The initial lanes rerun the relevant gates, exercise the load-bearing behavior on the real artifact, and audit the diff. Give review lanes distinct focuses relevant to the change. Use terminal tools for CLIs, [Browser tools](browser-tools.md) for UI, or the project's named driver. A comparison with trunk distinguishes an existing defect from a regression. A defect the patch copies or newly reaches belongs to the patch.

The parent reads the actual receipts before accepting a verdict. Send all proven findings to the implementation owner together, with a regression test or reproducible case. Verify the fix and affected callers. A minor fix does not restart every lane without evidence that their conclusions changed.

Record the checked head, base, and patch ID. [Shipping](../playbooks/shipping.md) owns reuse across rebases. A verdict covers a patch; CI covers a head. Reused evidence never excuses checking the changed behavior or the final merge result.

After verification, return to the selected Autopilot playbook for its final [Review loop](../../review-loop/SKILL.md) gate. This reference does not start another loop. Swarm receipts remain verification evidence and do not replace the loop's adversarial Interrogate assessment. Minor fixes inside the loop get affected verification; another full Swarm needs the substantial-change trigger above. Final review does not authorize extra runtime or production actions.

Interrogate otherwise runs when its own trigger applies. Orchestrate retains its selected unit-verification workflow and has no whole-program loop; its unit owners run the task playbook's loop.
