---
name: interrogate
description: "Adversarial multi-model review of a change. Use for /interrogate, 'challenge this', 'stress test this', 'tear this apart', or a contested design before it ships."
---

# Interrogate

Spawn one reviewer per model family to adversarially review a change. Every reviewer gets the same prompt and the same rubric. The signal comes from model diversity rather than assigned personas, because models differ in blind spots, priors, and reasoning patterns. Agreement across families is high-confidence. A lone finding is worth reading at lower confidence.

Model selection comes from `docs/agents/models.md`, written by `/setup-ayvbrg-stack`. This skill uses the `interrogate reviewers` panel. A missing route inherits the parent model as one reviewer.

The deliverable is a synthesized verdict. Nothing is auto-applied.

Distinct from the **code-review** skill, which checks a diff against documented standards and its originating spec. This one hunts for what nobody wrote down.

## Step 1: Determine scope

Identify what to review:

- Specific files or a diff the user pointed at.
- On a feature branch, `git diff <base>...HEAD` for the full changeset.
- The files behind recent work the user's message references.

Package the diff plus whatever surrounding context the reviewers need to understand it. They see none of this conversation.

## Step 2: State the intent

Write one clear paragraph on what this code is trying to accomplish, derived from the user's message, the commit messages, the pull request description, and the code itself.

Reviewers challenge whether the work achieves the intent well, not whether the intent is correct. When the intent is unclear, settle it before spawning anything.

## Step 3: Spawn reviewers

Launch every reviewer in one batch, read-only, by calling the Skill tool with `dispatching-parallel-agents`. A reviewer does not edit, commit, or delegate further.

Launch one reviewer per `interrogate reviewers` entry. The configured list owns the fan-out, including repeated or inheritance entries. Model-family diversity is the reason for the default list; route entries outside the current harness through the **Delegate** playbook.

Fill [`references/reviewer-prompt.md`](references/reviewer-prompt.md) with the stated intent, the diff or file contents, the rubric from [`references/rubric.md`](references/rubric.md), and the code-quality lens from [`references/code-quality-review.md`](references/code-quality-review.md). The same filled template goes to every reviewer.

## Step 4: Synthesize

Build one picture from what comes back.

1. Parse every finding.
2. Identify consensus. Findings raised independently by two or more families are the highest signal.
3. Identify lone findings. Still worth reading, weighted accordingly.
4. Deduplicate. Different models describe one issue differently, so merge them and record which raised it.
5. Note disagreements. One model flagging what another explicitly cleared is useful context for the verdict.

## Step 5: Lead judgment

You are the lead reviewer, a pragmatic senior engineer rather than a neutral aggregator. Read [`references/lead-judgment.md`](references/lead-judgment.md) for the framework.

Reviewers saw a slice. You have the goal, the constraints, and which tradeoffs were already settled. Use that context aggressively.

Sort every finding:

- **Act on.** Real correctness, security, or maintainability issues given the actual goals. These would block a real pull request.
- **Consider.** Legitimate, and you are unsure it outweighs the cost of addressing it now.
- **Noted.** Valid but not actionable. Context-dependent, premature, or low-impact at this stage.
- **Dismissed.** Wrong, nitpicky, or missing context, with a brief reason.

Each finding carries which models raised it, its category, and a one-line rationale for that category.

Verify any finding you are about to act on against the real code before you act. A confident reviewer is still a claim.

**Reply:** the intent paragraph, the reviewer list with finding counts, the four sorted buckets, and an agreement map saying where the families converged, where they split, and what that pattern tells you.
