---
disable-model-invocation: true
name: to-tickets
description: Break a spec, plan, or conversation into independently verifiable implementation tickets with explicit blocking edges in the configured tracker.
---

# Write implementation tickets

Read the supplied source and the workspace tracker. Work from the existing conversation and repository evidence. Use the caller's destination or the selected plan's `tickets/` directory. If a local tracker is needed, [Plan init](../plan-init/SKILL.md) creates it without an interview.

1. Read the spec and enough code to identify testable seams. Use the project's vocabulary and relevant ADRs.
2. Split the work into tracer bullets. Each ticket completes a narrow, observable path through the needed layers and has its own verification. Record only dependencies that genuinely gate its work.
3. For a wide mechanical refactor that cannot stay green in vertical slices, use expand, migrate, and contract phases. Keep each batch verifiable. When only the combined result can pass, name one integration branch and a final integration check.
4. Review the dependency graph yourself. Remove unnecessary edges and combine slices that cannot be verified independently. Publish the breakdown without a confirmation loop. If the user explicitly requested review before publication, present the numbered breakdown at that checkpoint.
5. Write one ticket per file or tracker issue in dependency order. Preserve existing IDs and progress when updating a breakdown. Work can start on any ticket whose blockers are done.

## Local tracker

Use `.plans/<state>/<plan-id>/tickets/<NN>-<slug>.md` under the existing plan. [Plan spec](../plan-spec/SKILL.md) and the workspace tracker own locations and lifecycle. A ticket does not move or close its parent plan.

```markdown
# <NN>: <Ticket title>

Spec: ../spec.md
Status: ready-for-agent
Blocked by: <ticket IDs>|none

## What to build

The observable result this slice delivers.

## Acceptance

- [ ] An observable result.

## Verification

The exact command, working directory, and expected result.
```

Use plain `Status:` and `Blocked by:` lines. Status is `blocked`, `ready-for-agent`, `in-progress`, or `done`. Reference stable ticket IDs, not titles or an informal "can start immediately" sentence.

## External tracker

When the workspace uses an external tracker and the request includes publishing tickets, create one issue per slice. Use native dependency relationships when available, otherwise link blocker IDs in the issue body. Apply the configured ready status. Preserve parent issues and unrelated tracker content.

## Finish

Verify that every dependency exists, the graph is acyclic, the first frontier is nonempty, and every ticket has observable acceptance and an executable check. Return the ticket paths or links and the first ready work. If implementation was already requested, return control to that workflow without another planning approval.
