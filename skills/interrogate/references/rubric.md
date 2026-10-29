# Review Rubric

Review through whichever lenses are relevant. Not every lens applies to every change. Use judgment.

## Correctness

Does the code actually do what the intent says it should?

- Edge cases: empty inputs, nil/undefined, boundary values, concurrent access
- Error handling: are errors caught, propagated, or silently swallowed?
- Off-by-one, type coercion, integer overflow, string encoding
- State management: race conditions, stale closures, dangling references
- Does the happy path work? Does the sad path work?
- Idempotency: what happens if this operation runs twice, or if a previous run crashed halfway? If the answer is "it depends on what state was left behind," there's a missing reconciliation step.
- Concurrency: if multiple actors can touch the same mutable state (files, branches, shared data), is access serialized structurally (locks, sequential phases, exclusive ownership), or by conventions that won't hold?
- For persisted state or external effects, what survives a code rollback? Check old and new reader/writer compatibility during the transition. Irreversibility alone is not a defect; verify rollback claims against the actual effects.
- For setup changes, check existing documented commands, environment variables, secrets, and ports. For gated behavior, trace disabled and unentitled paths, including requests and side effects beyond the UI.

When you find a potential bug, trace the execution path. Don't just flag "this could be nil". Show the call chain that makes it nil.

## Root Causes vs. Symptoms

Is the code fixing the actual problem or papering over a symptom?

Read beyond the changed lines to establish how the changed behavior fits its callers, callees, types, and sibling modules. Follow the call chain even when the diff raises no immediate suspicion. Interrogate's coverage requirement owns the completion criterion; a clean diff scan alone does not satisfy it.

For risky integrations, name the assumptions that make the change safe and establish them from evidence. Inspect the shipped dependency version and local patches when behavior depends on a library contract. Follow scheduling and teardown order, serialized formats, and cross-language consumers when symbol searches cannot establish the contract. Record assumptions that remain unproven under the coverage requirement.

- Guard clauses that mask a deeper invariant violation
- Retry logic that hides a broken contract
- Type casts that silence a modeling error
- If you see a workaround, ask: why is the workaround needed? What would a proper fix look like?
- A fix in module A that should really be a fix in module B's contract
- Instructions where structure would be better: if the fix is a comment saying "don't do X" or a convention someone has to remember, ask whether it could instead be a type constraint, a lint rule, or a runtime check that makes the wrong thing impossible

## Structural Integrity

Does the code fit well into the system it's part of?

- Boundary discipline: is validation at system boundaries, or scattered through business logic? Validate data once where it enters the system, then trust it internally.
- Abstraction level: is the code mixing high-level orchestration with low-level detail?
- Coupling: does this change introduce dependencies that will make future changes harder?
- Data model fit: do the data structures match the actual access patterns? The right structure makes downstream code obvious. The wrong one fights you at every turn.
- Bolted-on vs. integrated: was the change patched onto the existing design, or does it read as if the design always accounted for it? If the new requirement had been known from the start, would the code look like this?
- Legacy dual-paths: does the change introduce a new API while keeping the old one alive? If there are no external consumers, migrate callers and delete the old path in the same wave. Don't leave compatibility layers that will become permanent.

Don't penalize simple code for lacking abstraction. Premature abstraction is worse than duplication.

## Verification

Can you tell that this code works from reading it?

- Would a wrong result, skipped effect, or duplicate effect fail the test? Would a behavior-preserving internal refactor leave it passing? Derive expected results from requirements, worked examples, or an independent oracle. Shared production logic weakens the evidence but does not by itself prove a defect. Valid property and differential tests can establish behavior.
- Can the test observe the effect it claims to forbid? For example, pair a no-charge case with a charge case that proves the observer works.
- If this is a bug fix, does its regression test preserve the real trigger, including caller count, process boundaries, scheduling, and storage behavior? Check whether mocks or fakes remove the failure condition.
- If this touches an integration boundary: is the full path tested?
- Check the real thing, not a proxy. If the code checks liveness via file mtime or cached state instead of reading the actual value, that's a verification gap.
- For delegated or async work: does the code verify actual output artifacts, or does it trust self-reports and summaries?
- When a change adds or relies on a guardrail, trace its file selection, command wiring, job conditions, and exit propagation. Use existing safe negative fixtures or supplied failure evidence to check that violations are detected. Inspect raised budgets, widened allowlists, deleted assertions, and soft-failed checks for lost protection; judge intentional changes against the scoped requirements.
- When formal evidence is supplied, check that its bounds, assumptions, state writers, and atomic steps still describe the candidate. Distinguish a stale model from a product defect before trusting a pass or counterexample.

Scale verification to the deciding behavior. Keep the candidate unchanged; a new E2E suite, mutation-testing run, or formal model is not a prerequisite for every review.

## Complexity Budget

Is the complexity justified by what the code accomplishes?

- Code that could be simpler without losing correctness or clarity
- Abstractions that serve only one call site
- Configuration or parameterization for cases that don't exist yet
- Dead code, unused imports, vestigial parameters
- Over-engineering: "just in case" code paths with no current callers
- Obsolete compatibility paths kept alive for transitional stability that's no longer needed. If the migration is done, delete the scaffolding
- Does the user experience justify the complexity? Every feature, control, and option should earn its place. Half-finished features are worse than missing ones.

Simpler is better unless simpler is wrong. Three lines of duplication beat a premature abstraction.

## Security

Only flag security issues you can actually trace through the code. "This could be an injection vector" without showing the input path is not useful.

- User input flowing to dangerous sinks (SQL, shell, eval, innerHTML) without sanitization
- Authentication/authorization gaps in new endpoints
- Secrets in code, logs, or error messages
- TOCTOU (time-of-check-time-of-use) in security-critical paths
