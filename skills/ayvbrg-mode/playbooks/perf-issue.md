# Perf issue

Diagnose and fix a performance regression with baseline and post-fix measurements. You own the plan, review, and verification. Tie every fix to measured behavior.

1. Capture a baseline trace via the matching control skill.
2. Run [How](../../how/SKILL.md) to ground hypotheses. Measure before claiming a performance ceiling. Consult [Performance strategies](../references/perf-strategies.md) when forming hypotheses, and attempt a strategy only when the trace supports it.
3. Plan the fix from the trace. If it crosses a function boundary, run [Architect](../../architect/SKILL.md) first. Delegate implementation to the Performance implementer role in [Delegate roles](../references/delegates.md). Review the diff and capture a post-fix trace. Apply [Prove it works](../../principles/references/prove-it-works.md) to each attempt before the next.
4. Parse the artifacts into SQLite and compare the baseline and post-fix measurements. Report an inconclusive result or verification on the wrong surface as unverified.
5. Cite the measurement in the PR.
6. Run [Opening a PR](opening-a-pr.md).

For sustained improvement against a metric, use [Hillclimb](hillclimb.md).

**Reply:** baseline number, post-fix number, delta, artifact path.
