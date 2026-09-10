---
name: principle-prove-it-works
description: "Use when verifying a changed path, accepting delegated work, preparing to declare completion, or sequencing a multi-step change into units with direct checks."
disable-model-invocation: true
---

# Prove it works

Check the real artifact. A build, cached output, delegate summary, or indirect signal is not proof of behavior.

## Direct proof

Run the changed path from input to output. Read the actual value. For integrations, exercise the full communication path. For delegated work, inspect the diff and runtime result.

## Verifiable units

Break multi-step work into the smallest units that end in a check:

1. Start from a known-good state.
2. Make one change.
3. Run its real check.
4. Advance only when green.

Order commits and pull requests so the sequence proves the change. Useful shapes include a failing reproduction before its fix, a captured baseline before an intervention, or deletion before a redesign.

## Use deterministic tools

Use an existing deterministic check when it provides adequate proof. Build a tool when proof is missing or repeated manual work warrants one. Use a codemod, script, generator, query, or shared delegate brief as appropriate. Prove a new tool on one unit, make it safe to rerun, then use it for the rest.

A deterministic tool beats hand repetition and agent fan-out. Commit it when the work or proof must outlive the session. Keep it as small as the task allows.

When direct verification fails, inspect the observation method before changing the system.
