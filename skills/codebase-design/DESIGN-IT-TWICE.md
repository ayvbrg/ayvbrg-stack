# Design It Twice

Explore alternative interfaces for a chosen deepening candidate with parallel sub-agents. After Ousterhout: your first idea is unlikely to be the best. Uses the vocabulary in [SKILL.md](SKILL.md).

## Steps

1. **Frame the problem space** for the user: the constraints any new interface must satisfy, the dependencies it relies on and their category (see [DEEPENING.md](DEEPENING.md)), and a rough code sketch that makes the constraints concrete, not a proposal. Show it, then go straight to step 2; the user reads while the sub-agents work.
2. **Spawn 3 or more sub-agents in parallel**, each with a fresh context window and a **radically different** design constraint, so each returns a radically different interface:
   - Agent 1: "Minimize the interface: aim for 1–3 entry points max. Maximise leverage per entry point."
   - Agent 2: "Maximise flexibility: support many use cases and extension."
   - Agent 3: "Optimise for the most common caller: make the default case trivial."
   - Agent 4 (if applicable): "Design around ports & adapters for cross-seam dependencies."

   Each gets its own technical brief, separate from the step 1 framing: file paths, coupling details, dependency category, what sits behind the seam, and both the [SKILL.md](SKILL.md) vocabulary and the project's `GLOSSARY.md` vocabulary. Each returns:
   1. Interface (types, methods, params, plus invariants, ordering, error modes)
   2. Usage example showing how callers use it
   3. What the implementation hides behind the seam
   4. Dependency strategy and adapters
   5. Trade-offs: where leverage is high, where it's thin
3. **Present and compare.** Show the designs one at a time, then compare them in prose by **depth** (leverage at the interface), **locality** (where change concentrates), and **seam placement**. End with an opinionated recommendation: the strongest design and why, or a hybrid when elements combine well.
