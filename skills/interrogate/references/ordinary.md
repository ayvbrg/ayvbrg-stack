# Ordinary review

Review the prepared target in the current context. Assess correctness, requirements, repository standards, and caller-supplied review guidance together. Return one combined verdict. Additional reviewers run only when the user requests them.

## Inspect the change

Read the applicable sources collected in [Review context](context.md), including linked coding standards and local review conventions. Read caller-supplied lenses in full. Repository rules determine severity, accepted patterns, and what belongs in the report.

Trace changed behavior through its callers, data, boundaries, error paths, and tests. For a change spanning repositories, inspect both sides of each affected contract as one target. Use the base revision to distinguish introduced problems from existing defects.

Check the implementation against the stated requirements. Cite the originating issue or spec when available. Otherwise use the PR description or user's stated intent and identify that source. Report missing context without inventing requirements or skipping the code review.

For each suspected bug, establish the changed cause, reachable trigger, and wrong outcome. Try to refute it using callers, constraints, existing tests, or the narrowest safe probe. Discard a claim when its failure chain breaks. A documented-standard violation cites the source and rule. Treat baseline smells as judgment calls with concrete consequences, not automatic defects.

Read existing review threads and prior findings before reporting a duplicate. On re-review, assess each prior finding as fixed, still open, or reopened against the current target, then check for new defects. Group examples of the same defect rather than filing one finding per occurrence.

Use supplied check results as evidence for the revision they cover. Run focused checks when they settle an unresolved claim. Report verification gaps honestly. Broad gates, live services, and paid E2E runs follow the user's request and repository authorization rules.

## Return one verdict

Apply the repository's review format and severity rules when supplied. Otherwise group findings into Act on, Consider, Noted, and Dismissed, ordered by impact within each bucket. Standards, requirements, and correctness are evidence for a finding, not separate report sections.

Each actionable finding identifies the repository, file and line, triggering behavior or violated rule, consequence, supporting evidence, and smallest credible correction. Keep unsupported speculation and stylistic preference out of actionable findings. Record a refuted prior finding with its reason rather than silently reviving or dropping it.

Identify the reviewed revisions and paths, exclusions, standards and requirement sources, checks actually run, and remaining gaps. State when there are no actionable findings. Limit the verdict to the evidence and revision inspected. The PR workflow owns the final identity check and any authorized posting.
