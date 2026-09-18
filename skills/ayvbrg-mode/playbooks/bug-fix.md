# Bug fix

**You own this task. Diagnose, delegate the implementation, review, verify.**

Be scientific. Every shipped line traces to runtime evidence. Belt-and-suspenders that "might help" is a hypothesis, not a fix; it does not ship. When evidence refutes a hypothesis, revert what it motivated. The smallest change the evidence justifies ships, nothing more. Same discipline for Perf, where the evidence is the trace.

1. Run the **diagnosing-bugs** skill. Its first four phases own the feedback loop, minimised repro, ranked hypotheses, and instrumented root-cause evidence. Follow their stop conditions before planning a fix. Apply this playbook's stricter control rule: drive the matching surface yourself and exhaust the control skill before asking the user for an artifact or access.
2. Continue through the Phase 5 regression gate. Verify any existing fix artifact. For a verification-only request, report the result and finish. For a repair request, reuse a successfully verified fix and complete the authorized integration, verification, and delivery; finish when the requested target and outcome are satisfied. If the candidate fix fails verification, resume diagnosis. When a new repair is needed, run the **tdd** skill if the bug has a cheap local test path. Follow `diagnosing-bugs` at the highest correct seam and document when no correct seam exists.
3. Plan the repair. Apply the [mode's Architect trigger](../SKILL.md#non-negotiables) to decide whether design exploration is needed. Use the Bug-fix implementer role in `../references/delegates.md` with the confirmed mechanism, minimized repro, and exact scope. Review the diff.
4. Resume `diagnosing-bugs` Phase 5 classification and Phase 6 cleanup. Verify on the same surface with the original loop. "Inconclusive" or wrong-surface is not a pass; flag it. Unit tests show branch behavior, not bug absence.
5. Apply [Prove it works](../../principles/references/prove-it-works.md). Record failing-before and passing-after evidence from the original reproduction loop. Follow [diagnosing-bugs' regression gate](../../diagnosing-bugs/SKILL.md#then-fix) for automated coverage: record the regression test failing before the fix and passing afterward when a correct test boundary exists; otherwise document why none exists. The test and fix may share one passing commit; a failing intermediate commit is not required. Keep commits landable and preserve required checks and hooks.
6. Run **Opening a PR**.

**Reply:** what was broken, root cause, fix, how you verified. Paste failing-then-passing repro output verbatim.
