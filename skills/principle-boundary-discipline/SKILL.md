---
name: principle-boundary-discipline
description: "Use when placing validation, type narrowing, error handling, or adapters at system boundaries, separating business logic from framework wiring, or reviewing internal revalidation and leaked transport types."
disable-model-invocation: true
---

# Boundary discipline

Validate external input at entry boundaries. Internal code trusts invariants already established by types or prior validation while their assumptions remain valid. Keep business logic in pure functions and the shell thin and mechanical.

**Why:** Repeating established checks adds noise without new proof. Keep logic out of framework wiring so it can be tested without the framework.

**The pattern:**

- **At boundaries** (CLI args, config files, external APIs, network protocols): validate, return errors, handle defensively.
- **Inside the system:** use typed data and propagate errors. Check changing state and business-operation preconditions where those invariants are owned.
- **Across the boundary.** Expose domain concepts, not the boundary's private representation. Keep general-purpose mechanism inside and special-purpose policy at the edge.

**Applications:**

Validation and error handling:
- Validate config at parse time (the boundary), not inside business logic
- Parse raw data into domain types at the boundary
- Do not re-export transport, storage, framework, or wire types through the public interface
- No redundant nil checks deep in call chains if the boundary already validated

Code organization:
- Business logic in pure functions with no framework dependencies
- Parse functions: pure transforms from raw bytes to typed state
- Prompt construction: structured state in, string out
- Scoring and assessment: pure transforms from state to results

**The tests:**

- "Does this check repeat an established invariant under unchanged assumptions?" If yes, it is redundant.
- "Can this be a pure function that the shell just calls?" If yes, extract it.
