---
disable-model-invocation: true
name: principle-prove-it-works
description: "Use when choosing verification for a change or checking an artifact before declaring completion."
---

# Prove It Works

Verify the requested result against the actual artifact. Choose checks that can expose a failure in the changed behavior and complete the repository's required checks.

## Choose the evidence

- For prose or configuration, inspect the final diff and validate affected links, syntax, or loading behavior. A text-only edit does not require an application build.
- For code, exercise the changed path and relevant boundary cases. Build when compilation is part of the claim. A build alone does not prove runtime behavior.
- For an integration, exercise the communication path whose behavior changed. For a bug fix, rerun the original reproduction.
- For delegated work, inspect the output artifact and apply the assignment's acceptance checks. A delegate's summary alone is insufficient.

Reuse existing tests and tools. Add a regression test or script when it catches a meaningful failure or makes repeated verification reliable. For a reversible, low-impact edit, a focused direct check can be sufficient. Tests that merely restate the implementation add no evidence.

## Stop when the evidence is sufficient

Once the relevant checks pass and acceptance criteria are met, proceed to delivery. Broaden or repeat verification only for a new change, failure, unresolved risk, or required repository gate. Reuse passing evidence while its artifact, inputs, environment, and verification method remain unchanged.

When a check fails, examine both the observation method and the system. Fix failures caused by the requested change and rerun affected checks. Report inaccessible checks and inconclusive results as unverified, with the missing prerequisite.

Keep commands and results available to the reviewer. Use [Show me your work](../show-me-your-work/SKILL.md) when the work needs a durable decision trail.
