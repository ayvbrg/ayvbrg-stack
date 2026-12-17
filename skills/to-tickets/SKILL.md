---
name: to-tickets
description: Break a plan, spec, or the current conversation into tracer-bullet tickets with blocking edges, published to the configured tracker (one file per ticket locally, or native blocking links on a real tracker).
disable-model-invocation: true
---

# To Tickets

Break a plan, spec, or conversation into **tickets**: tracer-bullet vertical slices, each declaring the tickets that **block** it. The issue tracker and triage label vocabulary should have been provided to you; if not, tell the user to run `/setup-ayvbrg-skills`.

## 1. Gather context

Work from the conversation. If the user passes a reference (spec path, issue number or URL), fetch it and read its full body and comments.

## 2. Explore the codebase (optional)

Explore the code if you have not already. Use the project's domain glossary vocabulary in titles and descriptions, respect ADRs in the area, and look for prefactoring that makes the change easy before making the easy change.

## 3. Draft slices

<vertical-slice-rules>

- Each slice cuts a narrow but COMPLETE path through every layer (schema, API, UI, tests): vertical, NOT a horizontal slice of one layer
- A completed slice is demoable or verifiable on its own
- A slice carries, as acceptance criteria, the checks from the spec's Verification section that its code reaches
- Each slice is sized to fit in a single fresh context window
- Any prefactoring should be done first

</vertical-slice-rules>

Give each ticket its **blocking edges**: the tickets that must complete before it can start. A ticket with no blockers starts immediately.

**A wide refactor is the exception.** One mechanical change (rename a column, retype a shared symbol) whose **blast radius** breaks thousands of call sites at once cannot land as a green vertical slice, so sequence it as **expand–contract**:

1. Expand: add the new form beside the old so nothing breaks.
2. Migrate call sites in batches sized by blast radius (per package, per directory), each its own ticket blocked by the expand; CI stays green because the old form still exists.
3. Contract: delete the old form in a ticket blocked by every migrate batch.

When even the batches cannot stay green alone, let them share an integration branch that all block a final integrate-and-verify ticket; green is promised only there.

## 4. Quiz the user

Present the breakdown as a numbered list with each ticket's **Title**, **Blocked by**, and **What it delivers** (the end-to-end behaviour it makes work). Ask whether the granularity is right, whether each ticket depends only on tickets that genuinely gate it, and whether any should merge or split.

**Complete when:** the user approves the breakdown.

## 5. Publish to the configured tracker

The tickets are the same for every tracker; only the shape of the blocking edges changes. Publish in dependency order, blockers first.

- **Local files:** one file per ticket, never a combined file, at `.scratch/<feature-slug>/issues/<NN>-<slug>.md`, numbered from `01`, using the local template. "Blocked by" lists the numbers/titles it depends on.
- **A real tracker (GitHub, Linear, …):** one issue per ticket, using the issue template, so edges can reference real identifiers. Use the platform's native blocking relationship where it exists, otherwise list blockers in "Blocked by". If the source was an existing issue, make each ticket its sub-issue (tracker doc's operation). Apply the `ready-for-agent` triage label unless instructed otherwise.

Leave any parent issue unchanged and open. Work proceeds along the **frontier**: any ticket whose blockers are all done.

Write tickets without file paths or code snippets, which go stale fast. Exception: inline a prototype snippet that encodes a decision more precisely than prose (state machine, reducer, schema, type shape), trimmed to its decision-rich parts and noted as from a prototype.

**Complete when:** every approved ticket is published with its blocking edges.

<local-ticket-template>

# <NN>: <Ticket title>

**What to build:** the end-to-end behaviour this ticket makes work, from the user's perspective, not a layer-by-layer implementation list.

**Blocked by:** the numbers/titles of the tickets that gate this one, or "None (can start immediately)".

**Status:** ready-for-agent

- [ ] Acceptance criterion 1
- [ ] Acceptance criterion 2
- [ ] One box per verification check this slice reaches, such as "`formal-verify-<area>` passes, or its model is updated and its bug variants still fail" or "`verify-<app>` proves <user path>"

</local-ticket-template>

<issue-template>

## Parent (optional)

The parent issue's title followed by its reference on the tracker.

## What to build

The end-to-end behaviour this ticket makes work, from the user's perspective, not layer-by-layer implementation.

## Acceptance criteria

- [ ] Criterion 1
- [ ] Criterion 2
- [ ] One box per verification check this slice reaches, as in the local template

## Blocked by

- A reference to each blocking ticket, or "None (can start immediately)". Omit this section when blockers were set as native edges.

</issue-template>
