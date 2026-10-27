---
disable-model-invocation: true
name: interrogate
description: "Use for code-review, pr-review, review this code or PR, interrogate, adversarial review, multi-model review, challenge this, stress test this code, find blind spots, or tear this apart. Reviews against intent, standards, and the spec in the parent by default; explicit adversarial reviews use two independent delegates."
---


Before GitHub operations or publishing review text, follow [GitHub rules](../../rules/github.md). Use `gh`.
# Interrogate

Review in the parent by default, using its current model and no subagents. This includes ordinary code-review, pr-review, and bare Interrogate invocations.

Use **adversarial mode** when the user explicitly requests adversarial, independent, or multi-model review, or a calling workflow requires it. Implement spec requires this mode. Dispatch two independent reviewers through [Delegate](../delegate/SKILL.md), using the `interrogate reviewers` panel in the [shared model table](../ayvbrg-mode/references/delegates.md). The parent judges their findings; its own assessment does not replace either delegate.

Both modes use the same sources, rubric, and verdict. Review is read-only; return findings without applying changes.

## Step 1, Determine Scope

Identify what to review from context:

- If the user names a PR, resolve its head and base with `gh pr view` and review that PR's diff and source at the resolved head, not the current checkout by assumption.
- If the user points at specific files or a diff, use that
- If on a feature branch, run `git diff main...HEAD` (or the appropriate base branch) for the full changeset
- If the user's message references recent work, gather the relevant files

Package the diff (or file contents) plus any surrounding context files the reviewers need to understand the code.

## Step 2, State the Intent

Before reviewing, state the intent explicitly. Derive this from:

- The user's message
- Commit messages
- PR description if one exists
- The code itself

Write one clear paragraph. If you're unsure about the intent, ask the user before proceeding.

## Step 3, Identify the Spec Source

Use a spec supplied by the caller. Otherwise inspect issue references in the reviewed commits and PR, then matching documents under `docs/`, `specs/`, or `.scratch/`. Fetch referenced GitHub issues through `gh`; use another tracker only when the repository configures it. Read linked requirements and the tickets assigned to this change. Distinguish this candidate's obligations from later work in a stack.

If no source resolves, ask where the spec lives while continuing the standards review. An explicit statement that no spec exists needs no further question. Record `no spec available` or the inaccessible source; inferred intent is not proof of spec compliance.

## Step 4, Identify the Standards Sources

Read applicable repository instructions and coding guidance such as `CODING_STANDARDS.md`, `CONTRIBUTING.md`, and relevant linked documents. Record each source's path and scope. Supply these sources to every reviewer together with the existing code-quality lens.

Repository standards override baseline preferences. The smell baseline is a heuristic, not a documented violation. Skip formatting or lint complaints already enforced by tooling; report a remaining correctness problem when it has independent evidence. Missing repository standards do not prevent review with the baseline, but must be stated.

## Step 5, Review

**Parent mode:** perform the review yourself with the material below. Keep the current model; the delegate table does not select a model for this mode. Then proceed to Step 7 to assess the findings.

**Adversarial mode:** freeze the candidate and launch two read-only reviewers together through Delegate, one per `interrogate reviewers` entry, labeled A and B. Keep their investigations independent and the candidate unchanged. Delegate owns model validation, session overrides, fallback, and lifecycle handling. Two completed independent assessments are required; report missing assessments as incomplete review. If the panel does not contain two entries, resolve the configuration before dispatch.

Read `references/reviewer-prompt.md` and fill in the template with:
1. The stated intent
2. The diff or file contents
3. The review rubric from `references/rubric.md`
4. The code-quality lens from `references/code-quality-review.md`
5. Standards sources with their scope and accessible contents or paths
6. The spec and scoped ticket requirements, or their absence/access status

In parent mode, apply the template yourself. In adversarial mode, give both reviewers the same filled template. Every reviewer checks standards and spec coverage as well as the existing adversarial lenses; these are not separate reviewer assignments.

## Step 6, Synthesize

In adversarial mode, collect both results and build a unified picture:

1. **Parse all findings** from the reviewers
2. **Identify consensus**. Record independently corroborated findings; agreement does not replace evidence.
3. **Identify lone-model findings**. Assess their evidence as carefully as shared findings.
4. **Deduplicate**. Different models may describe the same issue differently. Merge these and note which models raised it.
5. **Note disagreements**. If one model flags something and another explicitly says the opposite, that's useful context for the verdict.

## Step 7, Lead Judgment

You are the lead reviewer, a pragmatic senior engineer, not a neutral aggregator.

Read `references/lead-judgment.md` for the full framework.

Categorize every finding using these buckets:

- **Act on**. Real issues affecting correctness, security, or maintainability given the actual goals. These would block a real PR.
- **Consider**. Legitimate points, but you're not sure they outweigh the cost of addressing them right now. Worth the user's attention.
- **Noted**. Technically valid but not actionable. Context-dependent, premature optimization, or low-impact given the current stage.
- **Dismissed**. Wrong, nitpicky, or missing context. Brief explanation why.

For each finding, include:
- Which model(s) raised it
- The category (act on / consider / noted / dismissed)
- A one-line rationale for the categorization

## Output Format

Present the verdict in this structure:

### Intent
> [The stated intent paragraph from Step 2]

[Name the standards and spec sources consulted, their scope, and any missing or inaccessible sources. Keep missing spec coverage distinct from a passing review.]

### Reviewers
- Parent mode: [current model], [N findings], reviewed in the parent.
- Adversarial mode: reviewer [A/B], [actual model], [N findings] (one bullet per delegate).

### Act On
[Findings that should be addressed. For each: description, which models raised it, why it matters.]

### Consider
[Findings worth thinking about. For each: description, which models raised it, tradeoff involved.]

### Noted
[Valid but low-priority. Brief list.]

### Dismissed
[Rejected findings with brief rationale.]

### Agreement Map
[Adversarial mode only: where did reviewers agree or disagree? Omit this section in parent mode.]
