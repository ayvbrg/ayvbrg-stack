# Plan startup

Use this procedure for a requested plan command or a program that needs durable local records. Ordinary implementation goes directly to its task playbook and can use the host's progress tools. A supplied work record already serving this task does not need a duplicate `.plans` entry.

1. **Reuse the assignment.** A delegate uses the caller's brief and records. Read-only work reads relevant records without initializing or claiming a tracker.
2. **Find the plan.** Read [Plan spec](../../plan-spec/SKILL.md) and an existing workspace tracker. Prefer the supplied plan ID or current work record. Search unresolved states by intent and retain completed work and live writer scopes. Initialize a missing local tracker with [Plan init](../../plan-init/SKILL.md) only when this workflow needs one.
3. **Capture once.** If no matching record exists, use [Plan add](../../plan-add/SKILL.md). A draft is enough to begin actionable work; a spec and tickets are optional until the task needs them.
4. **Continue the selected workflow.** Claim or resume local plan records through Plan spec. Return to the caller's chosen playbook. Explicit Autopilot, full, stack, or Orchestrate keeps that mode. A planning-only request ends with its plan. An implementation request continues into the matching task playbook without another approval or a universal Autopilot wrapper.

Finish when the work record, current position, and next action are clear. Keep working records local unless the delivery includes them.
