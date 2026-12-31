# To spec

Write `spec.md` from the conversation and the code as they stand. The interview is over; synthesize what is settled.

1. Read the code the change touches. Use the project's glossary terms, and respect the ADRs for the area.
2. Choose the seams to test at. Prefer an existing seam, and the highest one that shows the behavior. One seam is ideal.
3. Find the checks the project defines: `verify-*` skills drive the real app, and `formal-verify-*` skills model-check covered code. Run the project's router when it has one that maps paths to checks. Otherwise read each skill's covered paths.
4. Fill the template. Drop a section that has nothing to say. Leave out file paths and code, which go stale, except a prototype's snippet that states a decision more exactly than prose: a schema, a state machine, a type.

```markdown
---
type: Plan
description: Load before working on <the outcome, in a few words>.
state: ready
created: YYYY-MM-DD
owner: <harness and session ID>
repos: [<repo>]
prs: []
tags: [<tag>]
---

# <Outcome>

## Problem

What the user faces now, in their terms. Link the ticket or thread.

## Solution

What changes for them. Name the behavior to preserve and any text that must stay exact.

## User stories

Numbered, "As a <actor>, I want <feature>, so that <benefit>". Include them when the change has several kinds of user or many cases.

## Implementation decisions

The modules and interfaces that change, schema changes, API contracts, and the choice made between approaches with its reason.

## Testing decisions

The seams, the behavior each test shows, and similar tests to follow.

## Verification

Each `verify-*` skill to run and the path it must prove. Each `formal-verify-*` skill whose code the change touches, and whether its model changes. Any new way to lose money or data, or to race, that no check covers.

## PRs

| PR | Repository | Waits for | Live check |
| --- | --- | --- | --- |
| 1. <the one change> | <repo> | none | <the command or user path, and what passing looks like> |

## Tickets

1. [[plans/<slug>/tickets/01-<slug>]]

## Done when

- <a result someone can check, and the command or place that shows it>

## Out of scope

## Log

- YYYY-MM-DD: <a decision that changed the plan, and why>
```

`state` is `ready`, `open`, `done` or `dropped`. A plan with tickets leaves out `prs`, because each ticket names its own PR.
