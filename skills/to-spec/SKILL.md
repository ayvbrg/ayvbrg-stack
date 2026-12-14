---
name: to-spec
description: "Turn the current conversation into a spec on the project issue tracker, by synthesis with no interview."
disable-model-invocation: true
---

Synthesize the spec from the conversation and your codebase understanding, without interviewing the user. Setup supplies the issue tracker and triage labels; when they are missing, tell the user to run `/setup-ayvbrg-skills`.

1. Explore the repo as far as you still need. Use the domain glossary's vocabulary and respect ADRs in the area.
2. Sketch the seams for testing the feature: the highest seam possible, existing seams first, otherwise the highest new seam, aiming for one seam in total. Confirm the seams with the user.
3. Write the spec from the template below and publish it to the issue tracker with the `ready-for-agent` label and no further triage.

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

## Out of Scope

What this spec excludes.

## Further Notes

Anything else about the feature.

</spec-template>
