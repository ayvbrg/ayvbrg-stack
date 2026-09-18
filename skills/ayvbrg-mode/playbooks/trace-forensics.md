# Trace forensics

Diagnose slowness, unresponsiveness, leaks, or crashes from a supplied `.cpuprofile`, `Trace-*.json.gz`, `Spindump.txt`, or `.heapsnapshot`. You own the diagnosis and its source attribution.

Analyze the existing capture as a fixed dataset. For live process instrumentation, use [Runtime forensics](runtime-forensics.md). Choose tools for the format: DevTools or a trace parser for CPU profiles and compressed traces, a text editor for spindumps, and heap tools for heap snapshots.

1. Identify the format and load it with the appropriate tool. For large artifacts, follow [Guard the context window](../../principles/references/guard-the-context-window.md): delegate parsing to a subagent and keep the reduced findings in the main thread.
2. Convert the trace or heap snapshot into SQLite, with one row per sample, frame, or node. Make the data queryable before you analyze it.
3. Query the frames that account for the most time and follow the call tree to the hot path. For a leak, follow the retainer chain from the leaked object to a garbage collection root. For a spindump, find the thread stuck on CPU or blocked and identify its wait reason.
4. Map the hot frame to a file, symbol, and line using the artifact's symbols. Resolve missing source mappings or state that the artifact lacks the symbols needed for attribution.
5. When a paired capture exists, compare the before and after artifacts to distinguish the regression from background activity. Without a paired capture, label the finding as the strongest hypothesis the artifact supports, not a confirmed cause.
6. Return a cited diagnosis. Use [Investigation's read-only throughput checkpoint](investigation.md). If the user asks for a fix, route to [Bug fix](bug-fix.md) or [Perf issue](perf-issue.md).

**Reply:** the artifact paths and format, the reduced findings, the source location or missing symbols, and whether a paired capture confirmed the diagnosis.
