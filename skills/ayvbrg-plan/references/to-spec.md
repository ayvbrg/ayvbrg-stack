# To spec

This skill takes the current conversation context and codebase understanding and produces a spec. Do NOT interview the user; just synthesize what you already know.

The spec is `brain/plans/<slug>/spec.md`.

## Process

1. Explore the repo to understand the current state of the codebase, if you haven't already. Use the project's domain glossary vocabulary throughout the spec, and respect any ADRs in the area you're touching.

2. Sketch out the seams at which you're going to test the feature. Existing seams should be preferred to new ones. Use the highest seam possible. If new seams are needed, propose them at the highest point you can. The fewer seams across the codebase, the better - the ideal number is one.

Check with the user that these seams match their expectations.

3. Find the verification checks the project defines: real-app skills (`verify-*`) that drive the running product, and formal skills (`formal-verify-*`) that model-check covered code. Run the project's router when it has one that maps changed paths to them; otherwise read each skill's covered paths. Match them against the modules the spec touches.

4. Write the spec using the template below, then save it with `state: ready`.

<spec-template>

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

## Problem Statement

The problem that the user is facing, from the user's perspective.

## Solution

The solution to the problem, from the user's perspective.

## User Stories

A LONG, numbered list of user stories. Each user story should be in the format of:

1. As an <actor>, I want a <feature>, so that <benefit>

<user-story-example>
1. As a mobile bank customer, I want to see balance on my accounts, so that I can make better informed decisions about my spending
</user-story-example>

This list of user stories should be extremely extensive and cover all aspects of the feature.

## Implementation Decisions

A list of implementation decisions that were made. This can include:

- The modules that will be built/modified
- The interfaces of those modules that will be modified
- Technical clarifications from the developer
- Architectural decisions
- Schema changes
- API contracts
- Specific interactions

Do NOT include specific file paths or code snippets. They may end up being outdated very quickly.

Exception: if a prototype produced a snippet that encodes a decision more precisely than prose can (state machine, reducer, schema, type shape), inline it within the relevant decision and note briefly that it came from a prototype. Trim to the decision-rich parts, not a working demo, just the important bits.

## Testing Decisions

A list of testing decisions that were made. Include:

- A description of what makes a good test (only test external behavior, not implementation details)
- Which modules will be tested
- Prior art for the tests (i.e. similar types of tests in the codebase)

## Verification

The checks beyond tests that prove the change:

- Real-app: each `verify-*` skill to run and the user path it must prove.
- Formal: each `formal-verify-*` skill whose covered code the change touches, and whether it stays green or its model changes on purpose. A changed model still fails on its recorded bug variants.
- New risk: state the change adds that can lose money or data, or that races, with no formal check covering it. Say whether to add one with `/create-formal-verification-skill`, and why.

Write "None in this project" when the project defines no verification skills.

## PRs

| PR | Repository | Waits for | Live check |
| --- | --- | --- | --- |
| 1. <the one change> | <repo> | none | <the command or user path, and what passing looks like> |

## Tickets

1. [[plans/<slug>/tickets/01-<slug>]]

## Done when

- <a result someone can check, and the command or place that shows it>

## Out of Scope

A description of the things that are out of scope for this spec.

## Further Notes

Any further notes about the feature.

## Log

- YYYY-MM-DD: <a decision that changed the plan, and why>

</spec-template>

`state` is `ready`, `open`, `done` or `dropped`. A plan with tickets leaves out `prs`, because each ticket names its own PR. A plan with one phase leaves out `## Tickets`.
