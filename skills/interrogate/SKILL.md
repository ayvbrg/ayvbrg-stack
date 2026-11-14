---
disable-model-invocation: true
name: interrogate
description: "Use for code-review, pr-review, review this code or PR, interrogate, adversarial review, multi-model review, challenge this, stress test this code, find blind spots, or tear this apart. Reviews against intent, standards, and the spec in the parent by default; explicit adversarial reviews use two independent delegates."
---


Before GitHub operations or publishing review text, follow [GitHub rules](../../rules/github.md). Use `gh`.
# Interrogate

Review in the parent by default, using its current model and no subagents. This includes ordinary code-review, pr-review, and bare Interrogate invocations.

Use **adversarial mode** when the user explicitly requests adversarial, independent, or multi-model review, or a calling workflow requires it. Implement spec requires this mode. Step 5 loads the shared review inputs before dispatching two independent reviewers through [Delegate](../delegate/SKILL.md), using the `interrogate reviewers` panel in the [shared model table](../ayvbrg-mode/references/delegates.md). The parent judges their findings; its own assessment does not replace either delegate.

Use **single-reviewer mode** only when a calling workflow names it together with its reviewer role. [Review loop](../review-loop/SKILL.md) names it at `single` depth.

All modes use the same sources, rubric, and verdict. Review is read-only; return findings without applying changes.

## Step 1, Determine Scope

Identify what to review from context:

- Run `git status --short` first. Preserve unrelated changes and exclude them when the requested paths separate cleanly. Ask only when their ownership or scope cannot be resolved.
- If the user names a PR, resolve its head and base with `gh pr view` and review that PR's diff and source at the resolved head, not the current checkout by assumption.
- If the user points at specific files or a diff, use that
- For local branch changes, refresh the relevant remote refs and record the merge-base with the actual target branch. Review from that fixed base through the working tree, including staged, unstaged, and relevant untracked files. With no remote, use the caller's base or `HEAD` for uncommitted changes only.
- If the user's message references recent work, gather the relevant files

Record the absolute repository path, base SHA, candidate SHA and any uncommitted contents, scoped paths, and diff command. Record producer and consumer revisions when a contract spans repositories or stack layers. Scope limits which changes findings address; read dependencies outside those paths when needed to judge the change. Keep the base and command fixed across rechecks. A changed base or scope requires a fresh assessment of the affected work. Package surrounding code and available focused check results, including missing or pre-existing failures. Keep the candidate unchanged during review.

For an old or rebased PR, inspect relevant target-branch changes since divergence for superseding implementations, changed contracts, or duplicate ownership. Record the current target SHA separately from the fixed review base. When a previous head is available, use `git range-diff` to locate behavior lost or reintroduced during rebase, then verify it in the implementation. A clean rebase is not evidence of semantic compatibility. Review remains read-only; branch updates belong to [Modernise](../modernise/SKILL.md).

## Step 2, State the Intent

Before reviewing, state the intent explicitly. Derive this from:

- The user's message
- Commit messages
- PR description if one exists
- The code itself

Write one clear paragraph with the intended behavior and scope exclusions. State what the change must do for its users and callers, in the requester's terms. Leave out how the candidate does it and the author's names or compliance claims for its parts; reviewers receive the code and the standards and judge the mechanisms themselves. Resolve routine uncertainty from the sources above. Ask only when competing interpretations would change the verdict, while continuing independent checks.

## Step 3, Identify the Spec Source

Use a spec supplied by the caller. Otherwise inspect issue references in the reviewed commits and PR, then matching documents under `docs/`, `specs/`, or `.scratch/`. Fetch referenced GitHub issues through `gh`; use another tracker only when the repository configures it. Read linked requirements and the tickets assigned to this change. Distinguish this candidate's obligations from later work in a stack.

If no source resolves, ask where the spec lives while continuing the standards review. An explicit statement that no spec exists needs no further question. Record `no spec available` or the inaccessible source; inferred intent is not proof of spec compliance.

## Step 4, Identify the Standards Sources

Read applicable repository instructions and coding guidance such as `CODING_STANDARDS.md`, `CONTRIBUTING.md`, and relevant linked documents. Record each source's path and scope. Supply these sources to every reviewer together with the existing code-quality lens.

Repository standards override baseline preferences. The smell baseline is a heuristic, not a documented violation. Skip formatting or lint complaints already enforced by tooling; report a remaining correctness problem when it has independent evidence. Missing repository standards do not prevent review with the baseline, but must be stated.

## Step 5, Review

Before either review mode, read `references/reviewer-prompt.md`, `references/rubric.md`, `references/code-quality-review.md`, and `references/lead-judgment.md`. Fill in the reviewer template with:

1. The stated intent
2. The recorded candidate, base, diff or file contents, and check results
3. The review rubric
4. The code-quality lens
5. Standards sources with their scope and accessible contents or paths
6. The spec and scoped ticket requirements, or their absence/access status
7. The coverage requirement below and, for a recheck, the previous coverage record and findings ledger

### Establish coverage

Account for every changed behavior and scoped requirement. Use the full scoped diff, including deletions, tests, configuration, and migrations, to find those obligations. Trace each through the surrounding implementation: relevant callers, callees, types, persisted state, and producer or consumer contracts. Check entry, successful completion, and applicable failure, retry, cancellation, or recovery paths. Read enough to establish those paths and their invariants, without auditing unrelated code.

Keep a concise coverage record connecting each behavior to the file locations or symbols traced, evidence examined, and any material gap. A few coverage bullets suffice for a small change; group related paths and summarize checks rather than replaying every read or probe. A file list or search hit alone does not establish coverage. Follow truncated output or filtered snippets to the relevant complete implementation before drawing a conclusion. Investigate required paths even when the first diff pass raises no suspicion.

Treat earlier approvals and summaries as leads. Reuse evidence only after checking its source, reviewed revision, behavior, relevant dependencies, and applicability to this candidate. Code copied or newly reached by this change must satisfy its new callers, trust boundaries, resource limits, and state ownership. Similar code elsewhere does not establish that it is safe here.

Complete the assessment only when every obligation has evidence-backed coverage or an explicit gap. Missing access, unexamined paths, or unavailable deciding evidence leave the affected assessment INCOMPLETE, even with no findings. Check results and runtime evidence remain limited to what they actually exercised. A missing full gate or E2E run alone need not make a source review incomplete when the relevant behavior can be established safely from code and focused evidence.

### Apply the selected mode

**Parent mode:** perform the complete review yourself with the filled template and coverage requirement. Keep the current model; the delegate table does not select a model for this mode. After recording coverage and findings, proceed to Step 7.

**Adversarial mode:** freeze the candidate and launch two read-only reviewers together through Delegate, one per `interrogate reviewers` entry, labeled A and B. Give both the same filled template and require each to assess the whole supplied scope independently, including its own coverage record. Keep their investigations independent and the candidate unchanged. Delegate owns model validation, session overrides, fallback, and lifecycle handling. Two completed independent assessments are required; report missing or materially incomplete assessments as incomplete review. If the panel does not contain two entries, resolve the configuration before dispatch.

**Single-reviewer mode:** freeze the candidate and launch one read-only reviewer through Delegate using the role the calling workflow names. Give it the filled template and the whole supplied scope. One completed independent assessment is required; a missing or materially incomplete one is an incomplete review. Skip Step 6 and apply lead judgment in Step 7.

Every reviewer checks standards and spec coverage, and runs the template's deletion pass, as well as the adversarial lenses. These are not separate reviewer assignments.

## Step 6, Synthesize

In adversarial mode, collect both results and build a unified picture:

1. **Parse all findings** from the reviewers
2. **Identify consensus**. Record independently corroborated findings; agreement does not replace evidence.
3. **Identify lone-model findings**. Assess their evidence as carefully as shared findings.
4. **Deduplicate**. Different models may describe the same issue differently. Merge these and note which models raised it.
5. **Note disagreements**. If one model flags something and another explicitly says the opposite, that's useful context for the verdict.

## Step 7, Lead Judgment

You are the lead reviewer, a pragmatic senior engineer, not a neutral aggregator.

Apply the lead-judgment framework loaded in Step 5. Verify coverage as well as findings. In adversarial mode, a union of partial reviews does not satisfy the requirement for two independent complete assessments.

For a PR review, reconcile existing human and bot review threads after the independent assessment. Check imported claims against the recorded candidate, retain unresolved valid findings, and identify their source. Imported findings do not count as independent reviewer agreement. On rechecks, retain the supplied ledger and dispositions.

Categorize every finding using these buckets:

- **Act on**. Real issues affecting correctness, security, or maintainability given the actual goals. These would block a real PR.
- **Consider**. Legitimate points, but you're not sure they outweigh the cost of addressing them right now. Worth the user's attention.
- **Noted**. Technically valid but not actionable. Context-dependent, premature optimization, or low-impact given the current stage.
- **Dismissed**. Wrong, nitpicky, or missing context. Brief explanation why.

For each finding, include:
- A stable ID, retained across deduplication and rechecks
- Which model(s) raised it
- The category (act on / consider / noted / dismissed)
- A one-line rationale for the categorization

## Output Format

Present the verdict in this structure:

### Intent
> [The stated intent paragraph from Step 2]

[Name the standards and spec sources consulted, their scope, and any missing or inaccessible sources. Keep missing spec coverage distinct from a passing review.]

### Verdict
[APPROVE, CHANGES, or INCOMPLETE, tied to the recorded candidate and scope. Material coverage gaps or missing required assessments mean INCOMPLETE; still report proven findings. With complete coverage, unresolved Act On findings mean CHANGES; otherwise APPROVE. Optional suggestions alone do not require changes.]

### Coverage
[Connect every changed behavior and scoped requirement to the implementation paths traced, source locations, evidence, and any material gap. Identify the candidate and relevant dependency revisions. In adversarial mode retain each reviewer's coverage status. Keep this concise; link a longer record when one exists.]

### Reviewers
- Parent mode: [current model], [N findings], reviewed in the parent.
- Adversarial mode: reviewer [A/B], [actual model], [N findings] (one bullet per delegate).
- Single-reviewer mode: [role], [actual model], [N findings].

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

[For re-reviews, include prior finding dispositions and the evidence supporting reused coverage. Report actual reviewer settings and usage only when exposed.]
