---
name: interrogate
description: "Adversarial multi-model review of a diff, branch, PR, or design against the workspace's coding standards and the originating spec, returned as one bucketed verdict."
disable-model-invocation: true
---

# Interrogate

Use model diversity to review the same target against the same intent and lenses. Return one verdict. Do not apply changes.

## Step 1. Scope

Resolve the target from the request, in this order:

1. Files, a diff, or a ref range the user named.
2. On a feature branch, `git diff <base>...HEAD` against the repository's default branch, plus `git log <base>..HEAD --oneline`.
3. Otherwise the files touched by recent work in this conversation, or the design text the caller passed.

Confirm each ref resolves and the diff is non-empty before dispatch. Package the target with the surrounding context a reviewer needs to understand it.

## Step 2. Intent and spec

State the intended outcome in one paragraph from the request, commits, pull request, and code. Reviewers judge whether the work achieves that intent.

When the target is code in a workspace, find its originating spec, in this order:

1. Issue references in the commits or pull request, fetched per `docs/agents/issue-tracker.md` when that contract exists.
2. A path the caller passed.
3. A spec under `docs/`, `specs/`, or `.scratch/` matching the branch or feature.

Fold the spec into the intent. Record "no spec" when none is found and continue.

## Step 3. Standards

Collect the workspace's documented coding standards: `CODING_STANDARDS.md`, `CONTRIBUTING.md`, coding rules in root and nested `AGENTS.md` or `CLAUDE.md`, and anything under `docs/` that says how code is written. Add `references/smell-baseline.md`, which applies even when the workspace documents nothing.

A documented standard overrides the baseline and the bundled lenses where they disagree. Skip rules tooling already enforces.

Skip this step for a design target with no workspace.

## Step 4. Dispatch

Start every available row in the Reviewers table from `../ayvbrg-mode/references/delegates.md`. Its degradation rule applies. If one row remains, continue and state that the verdict has no cross-model corroboration.

Each reviewer is read-only and receives `references/reviewer-prompt.md` filled with:

1. the intent and the spec
2. the target and context
3. `references/rubric.md`
4. `references/code-quality-review.md`
5. the standards sources from step 3
6. any caller-supplied extra lens

Use the same filled prompt for every reviewer. Different personas would blur the model-family signal.

## Step 5. Judge

Read `references/lead-judgment.md`. Merge duplicate findings and note which reviewers raised each one. Agreement raises confidence. A lone finding still gets judged on evidence.

Assign every finding to one bucket:

- **Act on.** A real correctness, security, standards, or spec problem that blocks the stated intent.
- **Consider.** A real concern whose benefit may not repay its cost now.
- **Noted.** Valid context with no current action.
- **Dismissed.** Wrong, nitpicky, or missing context.

One list per bucket, worst first, whatever the finding's source. A standards breach cites its file and rule. A spec gap quotes the spec line. A baseline smell is a judgement call and reaches Act on only with a concrete failure behind it.

## Output

- **Intent.** The paragraph from step 2 and the spec source, or "no spec".
- **Reviewers.** One line per row: model and finding count.
- **Standards.** The sources read in step 3.
- **Act on, Consider, Noted, Dismissed.** Each finding names its location, its reviewers, its basis (standard, spec line, or lens), and one sentence of judgment.
- **Agreement.** Where reviewers agreed or diverged, and what that pattern says.
