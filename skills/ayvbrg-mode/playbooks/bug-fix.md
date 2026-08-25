### Bug fix

**You own this. Every shipped line traces to runtime evidence.** A change that "might help" is a hypothesis, not a fix, and it does not ship. When evidence refutes a hypothesis, revert what it motivated.

For a measured slowness the shape is identical. The repro is a benchmark, the evidence is a trace, and the baseline is captured before the first change.

1. Reproduce it yourself on the surface where it happens. Drive the browser, the CLI, the service, the editor. If it will not reproduce directly, force it. Synthesize the trigger, tighten the conditions, or instrument until it fires. Ask the user only after driving the surface as far as it goes, and say which specific thing you could not reach. A bug you cannot reproduce, you cannot prove fixed.
2. Call the Skill tool with `diagnosing-bugs` and binary-search the cause. Seed the hypotheses by calling the Skill tool with `how` over the affected subsystem and `why` for regression history, run in parallel. Each pass, take the split that cuts the most remaining space and get runtime evidence. When program state is unclear, add instrumentation and read it as the code runs, per **principle-fix-root-causes**.
3. Confirm the surviving mechanism with runtime evidence before you design the fix. A design grounded on a plausible unconfirmed cause can be unanimously wrong while the real cause sits one subsystem over.
4. Plan the fix. Crossing a function boundary means calling the Skill tool with `architect` first. Delegate implementation on `bug-fix`, or on `perf-issue` for measured slowness, from `docs/agents/models.md`. A sustained one-metric optimization loop uses `hillclimb`. Ship the smallest change the evidence justifies.
5. Write the failing regression test first at a real behavior seam by calling the Skill tool with `tdd`. Skip it with a stated reason when the test would be integration-heavy or the seam is unclear.
6. Verify on the same surface as step 1. The original repro now passes. "Inconclusive" and "passed on a different surface" are both failures, so flag them rather than banking them.
7. Stage the commits so the failing repro lands before the fix. The diff tells the story, per **principle-sequence-verifiable-units**.
8. Run **Opening a PR**.

**Reply.** What was broken, the root cause, the fix, and how you verified. Paste the failing-then-passing output verbatim.
