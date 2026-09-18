# Hillclimb

Improve one metric through repeated experiments against a target. Use for "hillclimb on X", "make startup 50% faster", "systematically drive down <metric>", or "keep trying until <metric> improves by N%". You own the metric, supervision, and review. Delegate the attempts. For a one-off fix, use [Bug fix](bug-fix.md) or [Perf issue](perf-issue.md).

Make one change, measure it, then keep or revert it before the next change. Require measured evidence for every improvement per [Prove it works](../../principles/references/prove-it-works.md).

1. Run [How](../../how/SKILL.md) over the target before choosing the metric. Name workload dimensions that can affect the result, such as data size, history, state, and concurrency. Select a realistic case that reproduces the user's complaint. If none does, establish the repro before starting attempts. Fix one metric, its improvement direction, and a completion target. Use the user's target when supplied; otherwise agree on it before starting. Include a minimum attempt count only when the user explicitly requests or agrees to one for sustained exploration. Preserve agreed budgets and stopping limits.
2. Build the measurement tool, prove its sensitivity, then freeze it per [Prove it works](../../principles/references/prove-it-works.md). Run contrasting realistic workloads and confirm that the target case reproduces the symptom while easier cases produce distinct measurements. Once frozen, one repeatable command emits the metric with enough samples to distinguish improvement from noise. Record the baseline and a passing regression check before any change.
3. Run [show-me-your-work](../../show-me-your-work/SKILL.md) to open the decision log. Use one `decision.tsv` row per attempt: id, hypothesis, change, before, after, delta, tests, verdict, and note. Record the verdict as kept or reverted. Read the log before each attempt to build on prior results. Keep it outside version control or gitignored so it survives reverts.
4. Ground each hypothesis in the architecture findings from step 1. Name a specific mechanism, such as "defer X off the boot path because it blocks first paint."
5. Loop, one hypothesis per iteration:
   - Delegate to the Hillclimb implementer role in [Delegate roles](../references/delegates.md) with one hypothesis and a narrow scope. When several independent hypotheses are ready, start one call per hypothesis in isolated worktrees.
   - Measure before and after with the frozen measurement tool, and run the regression check.
   - Accept only when the improvement exceeds noise and the regression check passes. Otherwise revert the change in full.
   - Make one commit per accepted fix. Stage only the files you changed with `git add <files>`. Log every attempt, kept or reverted.

   Verify each iteration before the next per [Prove it works](../../principles/references/prove-it-works.md). For unattended continuation, follow [Autonomous run's native lifecycle](autonomous-run.md#use-the-native-lifecycle). Hillclimb owns the experiment loop. Autonomous run owns continuation and goal status under the available tools' rules.

6. While the completion condition remains unmet and the agreed limits allow further work, continue past the first plateau. Try another strategy, combine promising attempts into a new hypothesis, reread the source, or test a larger change. Revert an improvement that breaks behavior. Keep a simplification that preserves the metric per [Laziness protocol](../../principles/references/laziness-protocol.md).
7. Distinguish target completion from an early stop:
   - **Target achieved.** The verified result meets the original target and any explicitly requested or agreed minimum attempt count is satisfied.
   - **Stopped short.** The remaining ideas offer too little improvement for their cost, or a blocker prevents further progress. Report the measured result, unmet conditions, and why you stopped.

   Keep the original completion condition. Once it is satisfied, finish the experiment loop and proceed to delivery. Otherwise, continue while cheap, untried hypotheses remain within the agreed limits. When blocked, state the blocker and the next useful action. A plateau or blocker does not satisfy the target or justify marking a native goal complete.

8. Run [Opening a PR](opening-a-pr.md) with the accepted commits stacked in acceptance order so the reviewer can follow each measured improvement.

**Reply:** target achieved or stopped short, the metric and target, baseline and final values with the percent delta, attempts kept and reverted, each accepted fix, the `decision.tsv` path, and the best next idea or blocker.
