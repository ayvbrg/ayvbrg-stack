---
name: principle-prove-it-works
description: "Use when work is nearing completion or needs staged delivery."
---

# Prove it works

Check the real artifact. A build, cached output, delegate summary, or indirect signal is not proof of behavior.

## Direct proof

Run the changed path from input to output. Read the actual value. For integrations, exercise the full communication path. For delegated work, inspect the diff and runtime result.

## Verifiable units

Apply [Sequence verifiable units](../principle-sequence-verifiable-units/SKILL.md) to multi-step work and delivery. Each completed unit must pass its check before dependent work begins.

## Use deterministic tools

Apply [Build the lever](../principle-build-the-lever/SKILL.md) to make nontrivial checks reproducible. Keep the command, inputs, result, and tested candidate available with the evidence.

When direct verification fails, inspect the observation method before changing the system.
