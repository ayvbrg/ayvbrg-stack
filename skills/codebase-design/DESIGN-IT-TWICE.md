# Design it twice

When the user wants alternative interfaces for a chosen deepening candidate, use this parallel subagent workflow. It follows Ousterhout's "Design It Twice" principle because the first idea is unlikely to be the best.

Use the [Codebase design vocabulary](SKILL.md#glossary).

## Process

### 1. Frame the problem space

Before spawning sub-agents, write a user-facing explanation of the problem space for the chosen candidate:

- The constraints any new interface would need to satisfy
- The dependencies it would rely on, and which category they fall into (see [DEEPENING.md](DEEPENING.md))
- An illustrative code sketch that makes the constraints concrete. Label it as an illustration rather than a proposed design.

Show this to the user, then immediately proceed to Step 2. The user reads and thinks while the sub-agents work in parallel.

### 2. Spawn sub-agents

Spawn 3+ sub-agents in parallel. Each must produce a **radically different** interface for the deepened module.

Give each subagent a separate technical brief with file paths, coupling details, the [dependency category](DEEPENING.md#dependency-categories), and what sits behind the seam. Keep this brief independent of the user-facing explanation in Step 1. Assign each agent a different design constraint:

- Agent 1: "Minimize the interface: aim for 1–3 entry points max. Maximise leverage per entry point."
- Agent 2: "Maximise flexibility: support many use cases and extension."
- Agent 3: "Optimise for the most common caller: make the default case trivial."
- Agent 4 (if applicable): "Design around ports & adapters for cross-seam dependencies."

Include both the architecture vocabulary and the project's `CONTEXT.md` vocabulary in each brief so the designs use consistent names.

Each sub-agent outputs:

1. Interface (types, methods, params, plus invariants, ordering, error modes)
2. Usage example showing how callers use it
3. What the implementation hides behind the seam
4. Dependency strategy and adapters (see [DEEPENING.md](DEEPENING.md))
5. Trade-offs: where leverage is high, where it's thin

### 3. Present and compare

Present designs sequentially so the user can absorb each one, then compare them in prose. Contrast by **depth** (leverage at the interface), **locality** (where change concentrates), and **seam placement**.

Recommend the strongest design and explain why. If elements from different designs would combine well, propose a hybrid.
