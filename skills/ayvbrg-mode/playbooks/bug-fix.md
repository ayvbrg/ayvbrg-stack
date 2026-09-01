### Bug fix

**You own this task. Diagnose, delegate the implementation, review, verify.**

Be scientific. Every shipped line traces to runtime evidence. Belt-and-suspenders that "might help" is a hypothesis, not a fix; it does not ship. When evidence refutes a hypothesis, revert what it motivated. The smallest change the evidence justifies ships, nothing more. Same discipline for Perf, where the evidence is the trace.

1. Call the Skill tool with `diagnosing-bugs`. Its first four phases own the feedback loop, minimised repro, ranked hypotheses, and instrumented root-cause evidence. Follow their stop conditions before planning a fix. Apply this playbook's stricter control rule: drive the matching surface yourself and exhaust the control skill before asking the user for an artifact or access.
2. Continue through the Phase 5 regression gate. If it finds an existing fix artifact, verify it and stop after reporting that result. Otherwise, Call the Skill tool with `tdd` when the bug has a cheap local test path. Follow `diagnosing-bugs` at the highest correct seam and document when no correct seam exists.
3. Plan the repair. If it crosses a function boundary, Call the Skill tool with `architect` first. Call the Skill tool with `codex-cli` using model `gpt-5.6-sol` and effort `high`. Give it the confirmed mechanism, minimised repro, and a specific scope. Review the diff.
4. Resume `diagnosing-bugs` Phase 5 classification and Phase 6 cleanup. Verify on the same surface with the original loop. "Inconclusive" or wrong-surface is not a pass; flag it. Unit tests show branch behavior, not bug absence.
5. Stage the commits so the failing repro lands before the fix in git history; the diff tells the story.
   This is the canonical **sequence-verifiable-units** principle skill, the failing test first and the fix on top.
6. Run **Opening a PR**.

**Reply:** what was broken, root cause, fix, how you verified. Paste failing-then-passing repro output verbatim.
