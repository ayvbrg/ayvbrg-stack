# Autonomous run

Pursue one objective until its completion condition is verified. Use for an explicit request to work toward a goal or keep working until a stated outcome. Codex's native goal lifecycle owns continuation across turns; this playbook owns the work contract.

## Define the goal

State the outcome, scope, constraints, and observable proof of completion. Preserve user-specified budgets and stopping points. A request to explain or plan a goal ends with that output; it does not start execution.

When the request selects execution of a ticket graph or a separate plan worker, use [Plan-dispatch](../../plan-dispatch/SKILL.md) as the execution process. Otherwise select the relevant task workflow from [Playbooks](../SKILL.md#playbooks). The goal supplies persistence without replacing that workflow's implementation or review requirements. A goal request alone does not authorize a separate app task; Plan-dispatch's launch boundary still applies.

## Use the native lifecycle

In Codex, inspect the available goal tools and current goal state. Continue an existing goal when it matches the request. Create a goal only when the user explicitly requests one; do not infer a new goal from an ordinary task or silently replace a different active goal. Set a token budget only when the user explicitly supplies one. Follow the live tool schema for lifecycle operations and status transitions.

Use [Codex goals](https://learn.chatgpt.com/use-cases/follow-goals) for the user-facing `/goal` controls. The user controls pause, resume, and clearing the goal. A status question or correction steers the active task; it does not end it unless the user asks to stop or changes the objective.

If native goals are unavailable, continue within the current session and state that automatic continuation between turns is unavailable. Do not construct a replacement timer or heartbeat loop to simulate goal mode.

## Make progress

Choose the next action from the current evidence, execute through the selected workflow, and check its result against the objective. Fix blockers within scope; record unrelated discoveries for later. Complete repository delivery through [Opening a PR](opening-a-pr.md).

Keep working while useful progress is possible. Wait on an available event or status tool only when progress depends on external work. Change approach when evidence rules out the current one; repeated identical failures are not progress.

Run [show-me-your-work](../../show-me-your-work/SKILL.md) for the decision trail. Use [Pause safely](pause-safely.md) for an explicit pause.

## Finish

Mark the goal complete only after the requested outcome and delivery are verified. Do not weaken the objective or report partial work as complete. For a blocker, preserve the evidence and next action, continue independent work, and follow the goal tool's criteria before marking it blocked. Respect a user stop or a runtime-enforced limit; neither establishes success.

**Reply:** objective, verified outcome, delivery links, material unresolved items, and any exact blocker. Report budget usage when the native goal tools require it.
