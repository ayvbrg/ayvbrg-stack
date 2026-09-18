# Adversarial review

Use two independent reviewers to assess the same target with the same lenses.

## Dispatch

Use the caller-supplied review panel when present. Otherwise dispatch both [Interrogate reviewers](../../ayvbrg-mode/references/delegates.md#interrogate-reviewers). Apply [Delegate's fallback policy](../../delegate/SKILL.md#choose-the-runner) to preserve the required count through automatic substitution. A complete verdict requires both independent assessments. If a working substitute is unavailable, report the review as incomplete and identify the missing assessment.

Each reviewer is read-only and receives the [reviewer prompt](reviewer-prompt.md) filled with:

1. the intent and the spec
2. the frozen target and context from the shared review context
3. the [rubric](rubric.md)
4. the [code-quality review](code-quality-review.md)
5. the standards sources from the shared review context
6. any caller-supplied extra lens

Use the same filled prompt for every reviewer. Different personas would blur the model-family signal.

## Judge

Read [Lead judgment](lead-judgment.md). Merge duplicate findings and note which reviewers raised each one. Agreement raises confidence. A lone finding still gets judged on evidence.

Assign every finding to one bucket:

- **Act on.** A real correctness, security, standards, or spec problem that blocks the stated intent.
- **Consider.** A real concern whose benefit may not repay its cost now.
- **Noted.** Valid context with no current action.
- **Dismissed.** Wrong, nitpicky, or missing context.

One list per bucket, worst first, whatever the finding's source. A standards breach cites its file and rule. A spec gap quotes the spec line. A baseline smell is a judgement call and reaches Act on only with a concrete failure behind it.

## Output

- **Intent.** The paragraph from the shared review context and the spec source, or "no spec".
- **Target.** The reviewed snapshot, resolved commits where applicable, included paths, and exclusions. State any later changes the verdict does not cover.
- **Reviewers.** One line per row: actual model and effort, completion status, finding count, and any substitution from the requested model with its reason. State any loss of model diversity.
- **Standards.** The sources collected in the shared review context.
- **Act on, Consider, Noted, Dismissed.** Each finding names its location, its reviewers, its basis (standard, spec line, or lens), and one sentence of judgment.
- **Agreement.** Where reviewers agreed or diverged, and what that pattern says.
