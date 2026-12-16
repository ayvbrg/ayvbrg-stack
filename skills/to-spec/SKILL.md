---
name: to-spec
description: "Turn the current conversation into a spec on the project issue tracker, by synthesis with no interview."
disable-model-invocation: true
---

Synthesize the spec from the conversation and your codebase understanding, without interviewing the user. Setup supplies the issue tracker and triage labels; when they are missing, tell the user to run `/setup-ayvbrg-skills`.

1. Explore the repo as far as you still need. Use the domain glossary's vocabulary and respect ADRs in the area.
2. Sketch the seams for testing the feature: the highest seam possible, existing seams first, otherwise the highest new seam, aiming for one seam in total. Confirm the seams with the user.
3. Find the verification checks the project defines: real-app skills (`verify-*`) that drive the running product, and formal skills (`formal-verify-*`) that model-check covered code. Run the project's router when it has one that maps changed paths to them; otherwise read each skill's covered paths. Match them against the modules the spec touches.
4. Write the spec from the template below and publish it to the issue tracker with the `ready-for-agent` label and no further triage.

Done when the issue is published with the label and every template section that has content.

<spec-template>

## Problem Statement

The user's problem, from the user's perspective.

## Solution

The solution, from the user's perspective.

## User Stories

A long, numbered list of user stories covering every aspect of the feature, each in the format:

1. As an <actor>, I want a <feature>, so that <benefit>

<user-story-example>
1. As a mobile bank customer, I want to see balance on my accounts, so that I can make better informed decisions about my spending
</user-story-example>

## Implementation Decisions

The decisions made: modules built or modified and their changed interfaces, the developer's technical clarifications, architectural decisions, schema changes, API contracts, and specific interactions.

Leave out file paths and code snippets, which go stale fast. Exception: a prototype snippet that encodes a decision more precisely than prose (state machine, reducer, schema, type shape) goes inline in its decision, trimmed to the decision-rich parts and marked as from a prototype.

## Testing Decisions

What makes a good test (external behavior only, never implementation details), which modules get tested, and prior art among the codebase's tests.

## Verification

The checks beyond tests that prove the change:

- Real-app: each `verify-*` skill to run and the user path it must prove.
- Formal: each `formal-verify-*` skill whose covered code the change touches, and whether it stays green or its model changes on purpose. A changed model still fails on its recorded bug variants.
- New risk: state the change adds that can lose money or data, or that races, with no formal check covering it. Say whether to add one with `/create-formal-verification-skill`, and why.

Write "None in this project" when the project defines no verification skills.

## Out of Scope

What this spec excludes.

## Further Notes

Anything else about the feature.

</spec-template>
