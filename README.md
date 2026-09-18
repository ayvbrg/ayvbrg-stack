# Use your agent skills

Start an engineering task with `$ayvbrg-mode` and describe the outcome you want. The mode selects a playbook, maintains the plan records, calls the relevant skills, assigns delegates, and verifies the result.

```text
$ayvbrg-mode Add resumable uploads. After an app restart, an interrupted
upload must resume from its last confirmed chunk. Verify the behavior
in the app and open a PR.
```

Expect verified changes, evidence of what ran, and a ready PR. State a narrower stopping point when you want investigation, planning, or local changes only. You do not need to approve routine engineering steps or prescribe a sequence of skills.

Examples use `$skill-name` notation in Codex. In Claude Code, use `/skill-name`. Replace example paths, plan IDs, and PR numbers with your actual targets. For another client, use its installed skill picker or ask the agent to follow the named `SKILL.md`.

## Set up a project

Install the catalog from the dotfiles checkout you intend to keep as the active source. Follow [installation and updates](REFERENCE.md#installation-and-updates), including the link check. Publishing a branch does not activate its skills.

In a project that needs tracker and agent context setup, ask:

```text
$init-ayvbrg-skills Set up this project's agent context and use local
Markdown plans under docs/plans. Preserve existing project conventions.
```

Name the project's existing issue service instead if that is where you track work. Global skill installation and project tracker setup are separate operations.

If the agent cannot exercise the real application yet, establish verification before a large change:

```text
$create-verification-skill Create a reusable verification workflow for
this app. Cover launching it, exercising uploads, and checking recovery
after restart. Record how to detect failure and retain evidence.
```

Use that project's actual verification skill in later requests. The original pstack article's `/control-app` is an example skill name, not a command supplied by this catalog.

## Investigate before choosing a fix

For an ambiguous report, ask the agent to explain the problem before changing the code:

```text
$ayvbrg-mode Read this issue and restate the underlying problem in plain
English. Investigate the code and relevant history. Separate observations
from hypotheses and explain what evidence would distinguish them.
Do not change code yet.
```

Use a direct skill when you know the question:

```text
$how Trace how cancelling an upload reaches the storage client.
```

```text
$why Explain why upload retries have this limit. Use Git history and
linked issues, and distinguish documented intent from inference.
```

To recover context from past work, name its scope:

```text
$recall Recover this project's Codex work on upload recovery from the
past week. Summarize decisions, failed attempts, and unfinished work.
```

For an explanation of the current recommendation, use `$wait-what`. Use `$teach` when you want a learning workspace with lessons across multiple sessions.

## Design with examples and prototypes

For a shared library or service, start with its callers:

```text
$ayvbrg-mode Design a reusable upload client. Start with a short tutorial
showing how an app starts, cancels, and resumes an upload. Compare designs
against that usage. Test uncertain behavior with prototypes. Return the
design and evidence without implementing the production version.
```

For a focused interaction, request a prototype directly through the mode:

```text
$ayvbrg-mode Prototype two ways to show upload recovery after restart.
Exercise both in the app and capture screenshots. Compare keyboard use,
error recovery, and clarity. Recommend one and stop after the comparison.
```

For a module boundary, `$architect` explores competing designs. It can proceed into implementation, so say `design-only` when that is your intended endpoint:

```text
$architect Design-only. Define the boundary between upload scheduling
and storage providers. Compare candidate interfaces and test the risky
assumptions with small experiments.
```

Once the design is established, ask the agent to implement it. You can also request design and implementation together from the start.

## Fix or build through delivery

Give the agent the observable result that counts as done:

```text
$ayvbrg-mode Upload cancellation sometimes leaves a background request
running. Reproduce it, fix the cause, verify cancellation in the app,
and open a PR with the evidence.
```

```text
$ayvbrg-mode Add webhook rate limiting. Existing callers must keep their
current API. Resolve technical uncertainties with prototypes, implement
the design, verify it, and open a PR.
```

For a performance target, include a baseline or a measurement requirement:

```text
$ayvbrg-mode Reduce the upload queue benchmark's p95 below 100 ms.
Measure the baseline, keep correctness checks passing, and record the
result of each experiment.
```

The agent selects the relevant implementation and review roles. You do not need to name a model for every step. Mandatory workflow checks remain in place when the agent works autonomously.

## Plan work across sessions or PRs

Ayvbrg mode maintains a durable plan for requested project changes automatically. You describe the outcome; it records the request, decisions, progress, verification, and delivery. Focused work follows its matching playbook with a concise record. A full spec and tickets are used when requested or needed for phased planning. Plan-dispatch runs explicitly selected ticket graphs and separate plan workers, with both independent reviews required on that route. You do not need to request a plan or invoke each stage.

```text
$ayvbrg-mode Fix upload recovery after restart. Work through the full
workflow autonomously, keep the plan current, and open a verified PR.
```

Expect the final reply to include the plan reference and delivery evidence. Read-only questions remain read-only. Existing tracker records are reused, including when you return in a later session.

For manual control, use idea → Wayfinder → spec → tickets → implementation. Each stage stops at the output you requested. The examples below show those deliberate stopping points.

For a large idea with unresolved decisions, use `$wayfinder` to map the questions. Wayfinder is an interactive decision workflow; it is not the default route for unattended implementation.

For a settled design, request a spec and ticket graph:

```text
$ayvbrg-mode Turn this upload recovery design into a multi-PR plan in our
configured tracker. Create a spec and dependency-linked tickets. Give
each ticket acceptance criteria and real verification steps. Stop after
planning.
```

Expect a spec reference, linked tickets, dependencies, and any remaining blockers. Then execute it:

```text
$ayvbrg-mode Execute plan <plan-id> here through verified PR delivery.
Keep going until the requested work is complete. Leave the PRs open.
```

Execution uses the current session by default. To keep a coordinator separate from implementation, request a worker:

```text
$ayvbrg-mode Execute plan <plan-id> in a new worker session. Coordinate it
through verified PR delivery and report the outcome here.
```

Say `launch only` if you want the current session to return after confirming the worker started. That does not mean the worker has finished.

You can request the whole sequence at once:

```text
$ayvbrg-mode Plan and implement the upload recovery migration. Reuse our
configured tracker. Resolve engineering decisions from evidence, create
verifiable tickets, execute them, and open ready PRs. Keep a decision trail.
```

For a configured local tracker, each plan keeps its spec, optional decision map, tickets, and progress together under `docs/plans/`. Formal plans move through `drafts`, `next`, `open`, and `done`. A concise record for focused work moves from `drafts` directly to `open`, then to `done` after verified delivery. Explicitly abandoned plans move to `discarded`. A plan in `next` has a settled spec but may still need tickets or completed prerequisites.

Use these commands when you want one part of that lifecycle:

- `$plan-add <idea>` captures a draft and stops without designing or implementing it.
- `$plan-write <plan-id>` turns settled context into a spec and moves the local draft to `next`.
- `$to-tickets <spec-reference>` creates the implementation graph in the configured tracker.
- `$plan-status` reports plans, workers, blockers, and recorded PR status without changing anything.
- `$plan-sync` reconciles delivery evidence and closes verified outcomes. It does not execute unfinished tickets.
- `$plan-retro <plans>` records evidence-backed workflow lessons from completed or discarded work.

The local `plan-*` record lifecycle requires a local plans tracker. For an external tracker, use `$to-spec` and `$to-tickets` for its native records; Plan-dispatch can execute that graph without creating a second local tracker. See the [plan contract](skills/plan-spec/SKILL.md) for storage and ownership.

## Leave work running and resume it

Specify a completion condition and the evidence you want to review:

```text
$ayvbrg-mode I'm stepping away. Complete the upload migration until no
old callers remain and recovery works after restart. Keep a decision
trail, verify each unit, and open ready PRs with the evidence.
```

To execute a settled ticket graph, ask `$ayvbrg-mode` to execute its plan reference; the mode uses Plan-dispatch internally. A record supplied only as context does not change the execution route. For large work without that graph, the mode uses Figure it out to organize the run and maintains the same durable plan lifecycle.

To pause and resume across sessions:

```text
$ayvbrg-mode Pause safely. Save a handoff with the branch, completed
checks, unresolved work, and the next action.
```

```text
$ayvbrg-mode Resume from <handoff-path>. Check it against current state
and continue the remaining work through verified PR delivery.
```

Instructions cannot keep a stopped client running. A separate worker requires a supported session launcher. If a session stops, use its saved records to resume.

## Review, monitor, and merge

Request review without edits:

```text
$interrogate Review the current changes, including local edits.
Report actionable findings without changing files.
```

After publication, choose the operation you want:

```text
$ayvbrg-mode Check PR 123 and report what is pending. Do not change anything.
```

```text
$ayvbrg-mode Babysit PR 123 until it is merge-ready. Fix valid blockers
and leave merging to me.
```

```text
$ayvbrg-mode Verify and merge PR 123.
```

Opening a PR ends the default delivery workflow. Monitoring and merging are separate requested outcomes. Plan closure follows the plan's declared delivery conditions; an open PR does not prove a required merge or rollout happened.

## Adapt examples from pstack

The [pstack planning article](https://x.com/poteto/status/2097732320606507506) describes investigation, usage sketches, prototypes, and architecture before tactical execution planning. Use those techniques with `$ayvbrg-mode` in place of `/poteto-mode`.

Keep these local differences in mind:

- Your plan records persist for handoffs, delivery reconciliation, and retrospectives.
- Your `$teach` creates a learning workspace. Use `$how`, `$why`, `$zoom-out`, or `$wait-what` for explanations in the current conversation.
- Your single `$principles` skill replaces the old individual principle commands. The mode loads the applicable references.
- Your delegate registry separates jobs and panels so each can be configured independently, even when roles use the same model.
- Your agents proceed through requested work without routine confirmation rounds. Explicit stopping points and unresolved product intent still matter.

## Look up configuration details

Use the [configuration reference](REFERENCE.md) for installation mappings, the complete skill catalog, playbook routes, task boundaries, and maintenance rules. Change job-specific models and effort in [Delegate roles](skills/ayvbrg-mode/references/delegates.md). The [Delegate skill](skills/delegate/SKILL.md) owns runner selection and fallbacks.
