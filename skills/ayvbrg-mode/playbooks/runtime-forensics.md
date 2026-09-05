# Runtime forensics

Diagnose leaks, unexpected CPU use, runtime slowness, or intermittent glitches through live captures and instrumentation. You own the diagnosis and its evidence. For an existing capture, use [Trace forensics](trace-forensics.md).

1. Capture the live signal through the matching control skill: a CPU profile for unexpected CPU use, a heap snapshot for a leak, or a CDP trace for a visual glitch.
2. Reduce the artifact to the relevant mechanism: the function on the hot path, the retainer chain from the leaked object to a garbage collection root, or the loop that runs without input. For large artifacts, follow [Guard the context window](../../principle-guard-the-context-window/SKILL.md): delegate parsing to a subagent and keep the reduced findings in the main thread.
3. Test the hypothesis with temporary instrumentation or a live code change that does not require reloading. Keep each probe within the authorized target, action, and scope. For production changes, follow [Authorization](../../../rules/authorization.md), including its requirements for deployments and destructive actions. Record the observed effect. Remove temporary instrumentation and revert diagnostic code changes after measurement, preserving unrelated state. Report any cleanup that remains incomplete.
4. Map the finding to the source file, symbol, and line that allocates or schedules the work.
5. Use [Investigation's read-only throughput checkpoint](investigation.md). Return a cited diagnosis. If the user asks for a fix, route to [Bug fix](bug-fix.md) or [Perf issue](perf-issue.md).

**Reply:** the captured signal, reduced findings, evidence that confirms or leaves the mechanism unresolved, source location, artifact paths, and any incomplete probe cleanup.
