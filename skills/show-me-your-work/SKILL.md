---
name: show-me-your-work
description: "Use when the user asks for an auditable decision trail, work is long-running, autonomous, or multi-phase, or a workflow needs a log of decisions and evidence for review after the user returns."
disable-model-invocation: true
---

# Show me your work

Keep one decision trail for work a human reviews after the fact.

## Format

Copy `references/decision-log-template.tsv`. Write one single-line row per decision:

- **ts.** ISO 8601 timestamp.
- **phase.** Phase or workstream.
- **decision.** What changed.
- **why.** The concrete reason.
- **evidence.** A commit, pull request, `file:line`, trace, screenshot, or artifact path.
- **result.** The observed state, such as `tests green`, `reverted`, `INCONCLUSIVE`, or `open`.

Use `scripts/log.sh <logfile> <phase> <decision> <why> <evidence> <result>`. It creates the header, sanitizes cells, and prevents spreadsheet formula execution.

Log forks, completed units, pivots, reverts, blockers, and gates. For a loop, log one row per iteration. Skip routine actions.

## Location

Keep the trail local at `decisions.tsv` or `.audit/<task-slug>.tsv` by default. Commit it only when the work is large or high-stakes enough that a reviewer needs the record in the pull request.

The log is append-only. Correct a bad row with a later row. Keep evidence as a pointer.

## Audit

Before handoff, audit the trail against the available conversation context and linked artifacts. If the user explicitly requests recall or a history search, read the [transcript rule](../../rules/transcripts.md) before retrieving stored history.

Check every row:

- The action happened.
- The evidence resolves and supports the result.
- Material forks, pivots, and abandoned approaches appear.
- Padding is absent.

Fix the log when it diverges from the evidence. Mark claims you cannot verify as unverified.

## Optional cross-model review

Run this only when the user asks or when a committed trail records high-stakes work. Pick one available row from [Decision trail reviewers](../ayvbrg-mode/references/delegates.md#decision-trail-reviewers), from a different model family than the worker when possible.

Give the reviewer the trail, available session context, linked artifacts, and any authorized transcript with its access boundaries. The reviewer flags unsupported decisions, skipped verification, risky choices, and missing events. End the handoff with an Attention section naming the reviewer and its flags. `No flags` is valid.

Other skills point here instead of restating this format.
