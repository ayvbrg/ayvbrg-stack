---
name: dispatching-parallel-agents
description: Dispatch parallel agents for independent research, codebase exploration, reviews, debugging, or implementation. Use when 2+ workstreams can proceed without shared mutable state or sequential dependencies.
---

# Dispatching Parallel Agents

## Overview

You delegate tasks to specialized agents with isolated context. By precisely crafting their instructions and context, you ensure they stay focused and succeed at their task. They should never inherit your session's context or history — you construct exactly what they need. This also preserves your own context for coordination work.

When a task contains multiple independent questions or workstreams, handling them sequentially wastes time. Research, exploration, review, debugging, and implementation can all happen in parallel when their inputs and outputs do not depend on one another.

**Core principle:** Dispatch one agent per independent problem domain. Let them work concurrently.

## Independence Gate

```mermaid
flowchart TD
    A{Multiple workstreams?} -->|No| B[Use one agent]
    A -->|Yes| C{Can each be completed independently?}
    C -->|No| D[Keep related work together]
    C -->|Yes| E{Can they run without shared mutable state?}
    E -->|No| F[Sequence the agents]
    E -->|Yes| G[Dispatch one agent per domain in parallel]
```

**Use when:**

- Research questions or source sets can be investigated independently
- Separate codebase areas can be explored without requiring each other's findings
- Review axes or artifacts can be assessed independently
- Multiple failures have different root causes
- Implementation work has non-overlapping ownership

**Keep work together or sequence it when:**

- One workstream consumes another's result
- The workstreams need a shared system-level understanding
- Agents would edit the same files or mutate the same external resource
- The boundaries are still unknown

## The Pattern

### 1. Identify Independent Domains

Group work by what each agent can complete independently:

- **Research:** One question, claim set, or source family
- **Exploration:** One subsystem, data flow, or architectural question
- **Review:** One review axis, artifact, or requirement set
- **Debugging:** One failure cluster with a distinct suspected root cause
- **Implementation:** One module or responsibility with exclusive ownership

Each domain must have its own inputs, output, and completion criterion. If two domains need the same evolving context or write target, combine or sequence them.

This step is complete when every proposed agent can finish without waiting for another agent's result and no concurrent pair shares mutable state.

### 2. Create Focused Agent Tasks

Each agent gets:

- **Specific scope:** One question, artifact, subsystem, failure cluster, or owned module
- **Clear goal:** One checkable outcome
- **Relevant context:** The evidence, requirements, paths, and constraints needed for that outcome
- **Expected output:** Findings, evidence, changes, verification, and remaining uncertainty as applicable

Use this harness-neutral prompt shape:

```text
Objective: <one checkable outcome>
Scope: <the agent's question, artifact, subsystem, or ownership boundary>
Context: <requirements, evidence, paths, symptoms, or source constraints>
Constraints: <behavior to preserve, actions to avoid, and approval boundaries>
Verification: <commands, citations, or observable completion criteria>
Return: <the exact report, evidence, or change summary required>
```

For research, require source citations and distinguish sourced fact from inference. For exploration, require file-and-line evidence. For implementation, assign non-overlapping ownership and require focused verification.

This step is complete when an agent can distinguish success from partial progress using only its assignment and available environment.

### 3. Dispatch in Parallel

Issue all independent subagent dispatches before waiting for any one result:

```text
Subagent: "Research the API's current rate-limit guarantees from primary sources"
Subagent: "Map the authentication flow and cite the controlling files and lines"
Subagent: "Review cancellation behavior against the documented requirements"
# All three run concurrently.
```

Multiple dispatch calls in one response produce parallel execution. One dispatch followed by a wait produces sequential execution.

This step is complete when every capacity-eligible independent workstream is running or deliberately queued for the next wave.

### 4. Review and Integrate

When agents return:

- Read each result and inspect its evidence, citations, or actual diff
- Confirm each agent stayed inside its scope
- Check results for factual, semantic, and file-level conflicts
- Run focused verification for each workstream
- Synthesize the results or run integrated checks across all changes

This step is complete when every workstream is accounted for, conflicts are resolved, and the combined result satisfies the parent task's completion criteria.

## Agent Prompt Quality

Good agent prompts are:

1. **Focused** - One clear problem domain
2. **Self-contained** - All context needed to understand the problem
3. **Bounded** - Explicit scope, ownership, and approval limits
4. **Verifiable** - Evidence or commands that distinguish done from partial
5. **Specific about output** - What should the agent return?

## Common Mistakes

**❌ Too broad:** "Research everything about this migration"

**✅ Specific:** "Find the documented breaking changes between versions 2 and 3, citing primary sources"

**❌ No context:** "Explore the architecture"

**✅ Context:** "Trace request authentication from the HTTP entrypoint to authorization and cite files and lines"

**❌ Overlapping ownership:** Two workers may edit the same module

**✅ Distinct ownership:** Give each worker separate files or keep the coupled change with one agent

**❌ Vague output:** "Look into it"

**✅ Specific:** "Return findings, supporting evidence, verification performed, and remaining uncertainty"

## When NOT to Use

**Dependent work:** One result determines another agent's task

**Shared understanding:** The question requires one coherent model of the entire system

**Unbounded exploration:** Independent questions cannot yet be named

**Shared state:** Agents would edit the same files or operate on the same mutable resource

## Generic Example

**Scenario:** Assess an SDK upgrade across external documentation, local usage, and test coverage.

**Independent domains:**

- Documentation researcher: Identify current deprecations and migration requirements from primary sources
- Codebase explorer: Map every local call site and configuration surface affected by the SDK
- Test reviewer: Assess existing coverage for the behaviors the upgrade could change

**Dispatch:**

```text
Agent 1 → Research official migration requirements
Agent 2 → Explore affected code paths
Agent 3 → Review behavioral test coverage
```

**Integration:** Reconcile the sourced requirements, affected call sites, and coverage gaps into one upgrade plan. Sequence any implementation after this read-only parallel phase if its tasks depend on the combined findings.

## Verification

After agents return:

1. **Review each result** - Understand the findings or changes
2. **Inspect the evidence** - Verify citations, file references, commands, and diffs
3. **Check for conflicts** - Reconcile inconsistent conclusions or overlapping edits
4. **Verify each domain** - Run its completion check
5. **Verify the whole** - Test or synthesize the integrated result
6. **Spot check** - Agents can make the same systematic error independently

## Claude Routing

In Claude, dispatch every subagent with `model: "opus"`.

## Codex Routing

This section applies only when the harness exposes Codex collaboration tools. In another agent harness, keep the workflow above and translate its generic subagent dispatches to that harness's native primitives.

Remain available to the user while agents work. Keep approval-gated, destructive, and external actions with the coordinating agent.

Before dispatch, use `list_agents` to check capacity. If independent domains exceed the available slots, dispatch them in waves. Then map the generic pattern to Codex as follows:

- Use `spawn_agent` once per independent domain without waiting between calls.
- Use `agent_type: "explorer"`, `fork_turns: "none"`, and `reasoning_effort: "low"` for narrow, read-only codebase questions.
- Use `agent_type: "default"` and `fork_turns: "none"` for research or review work that does not fit the codebase explorer role.
- Use `agent_type: "worker"`, `fork_turns: "none"`, and `reasoning_effort: "medium"` for routine implementation or `"high"` for difficult implementation.
- Give workers distinct file or responsibility ownership. Tell them they share the workspace, must preserve others' edits, and must not delegate further.
- Omit model overrides unless the user explicitly requests one.
- Use `send_message` to add context to running agents, `followup_task` to refine an idle agent's result, `interrupt_agent` to stop unsafe or overlapping work, and `wait_agent` for mailbox updates.

Agent changes are immediately visible in the shared workspace. Inspect the actual diff and evidence rather than trusting summaries, verify each result inside its assigned boundary, and run integrated checks after all results coexist.
