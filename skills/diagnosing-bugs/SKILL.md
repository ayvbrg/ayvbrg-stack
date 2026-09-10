---
name: diagnosing-bugs
description: "Use when the user asks to diagnose or debug a bug, reports broken behavior, exceptions, failures, or slowness, or needs a claimed fix checked against a reproducible failure."
---

# Diagnosing bugs

A discipline for hard bugs. Skip phases only when explicitly justified.

When you explore the codebase, read its `CONTEXT.md` if one exists. Check ADRs for the relevant modules.

## Redact

Before you show commands, outputs, or captured artifacts, replace every secret with `<REDACTED>`. Use environment variables for credentials in feedback loops. Captured artifacts can contain authentication headers. Quote only the lines needed for diagnosis, with secrets redacted.

If the redacted output is not enough to diagnose the bug, say so and ask the user.

## Phase 1: Build a feedback loop

Prioritize a **tight** feedback loop that fails on the reported bug. Bisection, hypothesis tests, and instrumentation use that signal to distinguish causes. Keep trying different ways to build the loop until it meets the completion criterion or you reach the access and evidence blocker below.

### Ways to construct one, in roughly this order

1. **Failing test** at whatever seam reaches the bug: unit, integration, e2e.
2. **Curl / HTTP script** against a running dev server.
3. **CLI invocation** with a fixture input, diffing stdout against a known-good snapshot.
4. **Headless browser script** (Playwright / Puppeteer) that drives the UI and asserts on DOM/console/network.
5. **Replay a captured trace.** Save a real network request / payload / event log to disk; replay it through the code path in isolation.
6. **Throwaway harness.** Spin up a minimal subset of the system (one service, mocked deps) that exercises the bug code path with a single function call.
7. **Property / fuzz loop.** If the bug is "sometimes wrong output", run 1000 random inputs and look for the failure mode.
8. **Bisection harness.** If the bug appeared between two known states (commit, dataset, version), automate "boot at state X, check, repeat" so you can `git bisect run` it.
9. **Differential loop.** Run the same input through old-version vs new-version (or two configs) and diff outputs.
10. **Human-in-the-loop bash script.** As a last resort, use the [human-in-the-loop template](scripts/hitl-loop.template.sh) to guide required human actions and capture their output.

### Tighten the loop

Once the loop runs, **tighten** it:

- Can I make it faster? (Cache setup, skip unrelated init, narrow the test scope.)
- Can I make the signal sharper? (Assert on the specific symptom, not "didn't crash".)
- Can I make it more deterministic? (Pin time, seed RNG, isolate filesystem, freeze network.)

A 30-second flaky loop is barely better than no loop; a 2-second deterministic one is tight, a debugging superpower.

### Non-deterministic bugs

The goal is not a clean repro but a **higher reproduction rate**. Loop the trigger 100×, parallelise, add stress, narrow timing windows, inject sleeps. A 50%-flake bug is debuggable; 1% is not, so keep raising the rate until it's debuggable.

### When you cannot build a loop

Stop and say so explicitly. List what you tried. Ask the user for: (a) access to whatever environment reproduces it, (b) a redacted captured artifact (HAR file, log dump, core dump, screen recording with timestamps), or (c) permission to add temporary production instrumentation. Do **not** proceed to hypothesise without a loop.

### Completion criterion: a tight loop that goes red

Phase 1 is done when the loop is **tight** and **red-capable**: you can name **one command** (a script path, a test invocation, a curl) that you have **already run at least once** (show the invocation and its output, redacted), and that is:

- [ ] **Red-capable**: it drives the actual bug code path and asserts the **user's exact symptom**, so it can go red on this bug and green once fixed. Not "runs without erroring"; it must be able to _catch this specific bug_.
- [ ] **Deterministic**: same verdict every run (flaky bugs: a pinned, high reproduction rate, per above).
- [ ] **Fast**: use the shortest faithful reproduction available. A slower loop is acceptable when shortening it would lose the failure.
- [ ] **Agent-runnable**: run it unattended when possible. When human actions are required, use the [human-in-the-loop template](scripts/hitl-loop.template.sh) and identify those actions.

If you catch yourself reading code to build a theory before this command exists, **stop: jumping straight to a hypothesis is the exact failure this skill prevents.** No red-capable command, no Phase 2.

## Phase 2: Reproduce + minimise

Run the loop. Watch it go red as the bug appears.

Confirm:

- [ ] The loop produces the failure mode the **user** described, not a different failure that happens to be nearby. Wrong bug = wrong fix.
- [ ] The failure is reproducible across multiple runs (or, for non-deterministic bugs, reproducible at a high enough rate to debug against).
- [ ] You have captured the exact symptom (error message, wrong output, slow timing) so later phases can verify the fix actually addresses it.

### When the loop drives a real UI

A UI loop is the weakest kind: slow, flaky, and easy to fake. If Phase 1 left you driving the app (loop type 4, or a project `verify-*` skill), hold it to these four rules.

- **Name both final states first.** Write down the correct one and the broken one before you drive. A loading spinner, an expected dialog, or a setup step is not the bug. The state that separates them is.
- **Go red twice, independently.** Reach the broken state, reset enough that the second run cannot inherit the first, then reach it again by the same path.
- **Drive it like a user.** Arrange preconditions freely: fixtures, flags, permissions, a seeded account. Reach the symptom itself only through actions a user could take. Setting internal state, calling a hidden method, writing to storage, or patching the DOM gives you a symptom you manufactured, not the one reported. Inspection stays read-only; a query that changes state is a UI action and must earn that name.
- **Prove the capture.** Have a second read-only reader answer one question about the screenshot or recording: does it visibly show the state that separates broken from correct? If the answer is no or unsure, capture better evidence or report that you could not reproduce.

Follow [Browser tools](../ayvbrg-mode/references/browser-tools.md) to select the app's integrated browser first, then Agent browser when unavailable. Drive the browser and capture video or traces with the selected tool's supported commands.

### Minimise

Once it's red, shrink the repro to the **smallest scenario that still goes red**. Cut inputs, callers, config, data, and steps **one at a time**, re-running the loop after each cut, and keep only what's load-bearing for the failure.

A minimal repro narrows the possible causes in Phase 3 and provides the regression scenario for Phase 5.

Done when **every remaining element is load-bearing**: removing any one of them makes the loop go green.

Do not proceed until you have reproduced **and** minimised.

## Phase 3: Hypothesise

Generate **3–5 ranked hypotheses** before testing any of them. Single-hypothesis generation anchors on the first plausible idea.

Each hypothesis must be **falsifiable**: state the prediction it makes.

> Format: "If <X> is the cause, then <changing Y> will make the bug disappear / <changing Z> will make it worse."

If you cannot state the prediction, discard the hypothesis or make it specific enough to test.

**Show the ranked list to the user before testing.** They often have domain knowledge that re-ranks instantly ("we just deployed a change to #3"), or know hypotheses they've already ruled out. Cheap checkpoint, big time saver. Don't block on it; proceed with your ranking if the user is AFK.

## Phase 4: Instrument

Each probe must map to a specific prediction from Phase 3. **Change one variable at a time.**

Tool preference:

1. **Debugger / REPL inspection** if the env supports it. One breakpoint beats ten logs.
2. **Targeted logs** at the boundaries that distinguish hypotheses.
3. Never "log everything and grep".

Tag every debug log with a unique prefix, such as `[DEBUG-a4f2]`, so you can find and remove the logs during cleanup.

**Perf branch.** For performance regressions, logs are usually wrong. Instead: establish a baseline measurement (timing harness, `performance.now()`, profiler, query plan), then bisect. Measure first, fix second.

## Phase 5: Fix + regression test

### Check for an existing fix

Before you write a fix, look for an existing artifact that plausibly addresses the symptom: an open PR, a merged commit, or a pushed branch. A claim alone is not a fix artifact.

If you find an artifact, verify it instead of writing your own fix. Run the Phase 1 loop against the baseline and observe the failure. Then run the same loop against the patched build with the same inputs and data. A loop that passes on both builds does not demonstrate that the patch fixed the bug.

If someone claims a fix, look for the referenced artifact. If you cannot find it, report the claim as unverified and continue the authorized diagnosis and repair under this skill's evidence gates. Pause for missing access or evidence only when that gap prevents further progress. State what is missing and which step it blocks.

### Then fix

Write the regression test **before the fix**, but only if there is a **correct seam** for it.

A correct seam is one where the test exercises the **real bug pattern** as it occurs at the call site. If the only available seam is too shallow (single-caller test when the bug needs multiple callers, unit test that can't replicate the chain that triggered the bug), a regression test there gives false confidence.

**If no correct seam exists, that itself is the finding.** Note it. The codebase architecture is preventing the bug from being locked down. Flag this for the next phase.

If a correct seam exists:

1. Turn the minimised repro into a failing test at that seam.
2. Watch it fail.
3. Apply the fix.
4. Watch it pass.
5. Re-run the Phase 1 feedback loop against the original (un-minimised) scenario.

### Classify before publication

Give every proposed change one label:

- **Direct repair.** The change is necessary for the original minimised repro and Phase 1 loop to go green.
- **Regression coverage.** The test or fixture proves the same failure chain goes red before the repair and green after it.
- **Optional hardening.** The change improves an adjacent failure path but the original loop passes without it.

Use the Phase 1 loop to decide. Remove each proposed code change in turn and re-run the original loop. Test dependent edits as one coherent group when removing them individually would prevent the loop from reaching the original symptom; state why the edits must stay together. A build or setup failure alone does not establish necessity: the loop must reproduce the original failure without the change or group and pass with it. A change or group is not direct repair when the loop stays green without it. Drop unrelated changes as out of scope.

Rollout prerequisites contain only direct repair and regression coverage. Put optional hardening in a separate commit, pull request, or issue when that keeps its status clear. Describe it as defense in depth, not part of the root-cause fix.

Phase 5 is complete when every changed artifact has one category and the rollout prerequisites contain no optional hardening.

## Phase 6: Cleanup

Required before declaring done:

- [ ] Original repro no longer reproduces. Reuse a recorded passing Phase 1 run only when the code, inputs, environment, and verification method remain unchanged. Otherwise re-run the loop after cleanup, including instrumentation removal.
- [ ] Regression test passes (or absence of seam is documented)
- [ ] All `[DEBUG-...]` instrumentation removed (`grep` the prefix)
- [ ] Throwaway prototypes deleted (or moved to a clearly-marked debug location)
- [ ] The hypothesis that turned out correct is stated in the commit / PR message, so the next debugger learns
