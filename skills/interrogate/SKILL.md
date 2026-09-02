---
name: interrogate
description: "Run an adversarial multi-model review and synthesize the findings."
disable-model-invocation: true
---

# Interrogate

Use model diversity to review the same change against the same intent and lenses. Return a verdict. Do not apply changes.

## Step 1. Scope

Resolve the review target from the user's files, diff, branch, or recent work. Package the target with the surrounding context needed to understand it.

State the intended outcome in one paragraph from the request, commits, pull request, and code. Reviewers judge whether the work achieves that intent.

## Step 2. Dispatch

Start every available row in the Diversity panel from `../ayvbrg-mode/references/delegates.md`. Its degradation rule applies. If one row remains, continue and state that the verdict has no cross-model corroboration.

Each reviewer is read-only and receives:

1. the intent
2. the target and context
3. `references/rubric.md`
4. `references/code-quality-review.md`
5. any caller-supplied extra lens
6. `references/reviewer-prompt.md`

Use the same filled prompt for every reviewer. Different personas would blur the model-family signal.

## Step 3. Judge

Read `references/lead-judgment.md`. Merge duplicate findings and note which reviewers raised each one. Agreement raises confidence. A lone finding still gets judged on evidence.

Assign every finding to one bucket:

- **Act on.** A real correctness, security, or maintainability problem that blocks the stated intent.
- **Consider.** A real concern whose benefit may not repay its cost now.
- **Noted.** Valid context with no current action.
- **Dismissed.** Wrong, nitpicky, or missing context.

Return the intent, available reviewers, the four buckets, and meaningful agreements or disagreements. Every finding names its reviewers and gives one sentence of judgment.
