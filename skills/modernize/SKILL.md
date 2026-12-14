---
name: modernize
description: >-
  Modernize an old PR: re-judge its idea against the current base, then rebase it
  or recommend rework or closure. Use when asked to rebase a PR or "modernize".
---

# Modernize

Modernize the idea, not just the branch: a clean rebase does not prove the PR still belongs in the product.

## Guardrails

- Pull the latest origin for your branch, `main`, the base branch, and every other related branch before starting.
- Treat existing worktree changes as user-owned; work in a disposable worktree when the active one is dirty or in use.
- Modernizing authorizes rebasing and updating the PR branch only. Merging, closing, changing the base, and expanding scope each need explicit permission.
- Push a rebased branch only with `--force-with-lease` against the head SHA observed before the rebase. If the lease fails, fetch and reassess.
- Post a PR comment only when the user asked for one, through the `leaving-pr-comments` skill.

## 1. Establish the PR's intent

Record the PR's URL, state, base, head repository and branch, head SHA, author, checks, and review state. Read the title, body, linked issues, commits, review threads, and complete diff. Fetch the PR's actual base branch (usually `main`) and head, and record the merge base so the PR and later base changes compare separately.

**Complete when:** you have stated the smallest coherent goal the PR was trying to accomplish, before judging its implementation.

## 2. Check what changed around it

Inspect base-branch commits and diffs since the merge base. Search merged and open PRs when titles, code paths, or behavior suggest a replacement or competing implementation. Look beyond overlapping lines; "no conflicts" is not "current":

- Has the same user-facing problem already been solved?
- Did APIs, types, schemas, dependencies, or architectural boundaries change?
- Do both sides now claim ownership of the same behavior or invariant?
- Was the changed code deleted, moved, or intentionally simplified?
- Would landing the PR restore an old behavior or create two ways to do the same thing?
- Is the original benefit still worth the maintenance cost?

## 3. Choose a disposition before pushing

- **MODERNIZE**: the goal is useful and the implementation is still the right shape. Rebase, resolve, test, and update the branch.
- **REWORK**: the goal is useful, but a mechanical rebase would preserve the wrong implementation. Explain the smallest credible rewrite and stop before pushing unless the user also asked for that rework.
- **CLOSE**: superseded, obsolete, directionally wrong, or no longer worth its cost. Cite concrete evidence and stop without rebasing.

Recommend `CLOSE` when the evidence supports it. Age alone is not evidence, and sunk effort is no reason to keep a PR alive.

## 4. Rebase without losing intent (MODERNIZE)

1. Create a local branch or disposable worktree at the recorded PR head and rebase it onto the freshly fetched base.
2. Resolve each conflict by the PR's intent and the base's newer invariants. If a conflict reveals a product or architecture disagreement, stop and reconsider the disposition in section 3 instead of guessing.
3. Compare the pre-rebase and post-rebase commit series with `git range-diff` and inspect the final diff: no intentional behavior lost, no already-landed behavior reintroduced.
4. Run the repository's focused checks for the touched area, separating real failures from pre-existing or infrastructure ones.
5. Push with the lease from the guardrails.

## 5. Report

Lead with `MODERNIZE`, `REWORK`, or `CLOSE` and the reason. Then summarize:

- meaningful changes on the base branch;
- conceptual conflicts, or confirmation that none were found;
- the rebase and push result, if performed;
- checks run and their results;
- the remaining decision or work, with a link to the PR.

Separate observed facts from judgment, and say what could not be verified.
