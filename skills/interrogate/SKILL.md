---
name: interrogate
description: "Use for an explicit user request to review a diff, branch, pull request, design, or in-progress work, including a PR-review workflow carrying that request, or when Work until done requires adversarial review."
disable-model-invocation: true
---

# Interrogate

Use model diversity to review the same target against the same intent and lenses. Return one verdict. Do not apply changes.

## Activation boundary

Run the two-reviewer adversarial review only when Work until done requires it or the user explicitly requests a review through Interrogate or the PR-review workflow. A natural-language request to review a named target counts as an explicit request. Routine implementation, design, testing, cleanup, commits, and publication use the owning agent's inspection and appropriate verification. A workflow reference or a general confidence question alone does not activate this skill. If neither trigger applies, return control to the caller without dispatching reviewers.

## Step 1. Scope

Resolve the target from the request, in this order:

1. The files, diff, pull request, ref range, or design the user named. Preserve an explicit committed range or PR target; local edits do not expand it. Named files use their current contents unless the caller specifies a revision.
2. For "review this" or an in-progress review, use the work under discussion, including its committed changes, staged and unstaged edits, and relevant untracked files. Exclude unrelated local work and name those exclusions. If the conversation supplies no narrower scope, use the current branch's changes and local work.

For a current-work review, inspect `git status --porcelain=v1 --untracked-files=all`. On a feature branch, resolve the repository's default branch and compute `git merge-base <base> HEAD`. Compare that commit to the working tree with `git diff --binary <merge-base> -- <scoped-paths>` and include `git log <base>..HEAD --oneline` as context. On the default branch, compare local work with `HEAD`. Git diff omits untracked files, so include the selected untracked files' contents separately. If staged and working-tree versions differ, capture that distinction with `git diff --cached --binary` and `git diff --binary`, restricted to the same scope. Judge the assembled current version unless the caller asks for the staged version.

Confirm each requested ref resolves. Freeze the selected diff, file contents, and necessary context in a temporary review artifact without changing the source index or working tree. Record the base and head commit IDs where applicable and the included paths. Check that the captured inputs did not change during collection; refresh the artifact if they did. Every reviewer receives the same artifact. An empty committed diff does not exclude local edits, untracked files, named-file reviews, or design text. If the resolved target has no reviewable content, report that before dispatch.

## Step 2. Intent and spec

State the intended outcome in one paragraph from the request, commits, pull request, and code. Reviewers judge whether the work achieves that intent.

When the target is code in a workspace, find its originating spec, in this order:

1. Issue references in the commits or pull request, fetched per `docs/agents/issue-tracker.md` when that contract exists.
2. A path the caller passed.
3. A spec under `docs/`, `specs/`, or `.scratch/` matching the branch or feature.

Fold the spec into the intent. Record "no spec" when none is found and continue.

## Step 3. Standards

Collect the workspace's documented coding standards: `CODING_STANDARDS.md`, `CONTRIBUTING.md`, coding rules in root and nested `AGENTS.md` or `CLAUDE.md`, and anything under `docs/` that says how code is written. Add the [smell baseline](references/smell-baseline.md), which applies even when the workspace documents nothing.

A documented standard overrides the baseline and the bundled lenses where they disagree. Skip rules tooling already enforces.

Skip this step for a design target with no workspace.

## Step 4. Dispatch

Dispatch both rows in the [Reviewers table](../ayvbrg-mode/references/delegates.md#reviewers). Apply [Delegate's fallback policy](../delegate/SKILL.md#choose-the-runner) to preserve the required count through automatic substitution. A complete verdict requires both independent assessments. If a working substitute is unavailable, report the review as incomplete and identify the missing assessment.

Each reviewer is read-only and receives the [reviewer prompt](references/reviewer-prompt.md) filled with:

1. the intent and the spec
2. the frozen target and context from step 1
3. the [rubric](references/rubric.md)
4. the [code-quality review](references/code-quality-review.md)
5. the standards sources from step 3
6. any caller-supplied extra lens

Use the same filled prompt for every reviewer. Different personas would blur the model-family signal.

## Step 5. Judge

Read [Lead judgment](references/lead-judgment.md). Merge duplicate findings and note which reviewers raised each one. Agreement raises confidence. A lone finding still gets judged on evidence.

Assign every finding to one bucket:

- **Act on.** A real correctness, security, standards, or spec problem that blocks the stated intent.
- **Consider.** A real concern whose benefit may not repay its cost now.
- **Noted.** Valid context with no current action.
- **Dismissed.** Wrong, nitpicky, or missing context.

One list per bucket, worst first, whatever the finding's source. A standards breach cites its file and rule. A spec gap quotes the spec line. A baseline smell is a judgement call and reaches Act on only with a concrete failure behind it.

## Output

- **Intent.** The paragraph from step 2 and the spec source, or "no spec".
- **Target.** The reviewed snapshot, resolved commits where applicable, included paths, and exclusions. State any later changes the verdict does not cover.
- **Reviewers.** One line per row: actual model and effort, completion status, finding count, and any substitution from the requested model with its reason. State any loss of model diversity.
- **Standards.** The sources read in step 3.
- **Act on, Consider, Noted, Dismissed.** Each finding names its location, its reviewers, its basis (standard, spec line, or lens), and one sentence of judgment.
- **Agreement.** Where reviewers agreed or diverged, and what that pattern says.
