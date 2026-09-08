# Review context

Both review modes require these steps. Context is ready when the target and revision are identified, requirements and applicable standards have been read, and missing or inapplicable sources are recorded. A missing spec does not prevent review of the available code and standards. An unavailable target or unresolved revision prevents a verdict. Prepared reviewer briefs reuse this context after checking its identities and sources; they do not trigger another review dispatch.

## Scope

Resolve the target from the request, in this order:

1. The files, diff, pull request, ref range, or design the user named. Preserve an explicit committed range or PR target; local edits do not expand it. Named files use their current contents unless the caller specifies a revision.
2. For "review this" or an in-progress review, use the work under discussion, including its committed changes, staged and unstaged edits, and relevant untracked files. Exclude unrelated local work and name those exclusions. If the conversation supplies no narrower scope, use the current branch's changes and local work.

For a current-work review, inspect `git status --porcelain=v1 --untracked-files=all`. On a feature branch, resolve the repository's default branch and compute `git merge-base <base> HEAD`. Compare that commit to the working tree with `git diff --binary <merge-base> -- <scoped-paths>` and include `git log <base>..HEAD --oneline` as context. On the default branch, compare local work with `HEAD`. Git diff omits untracked files, so include the selected untracked files' contents separately. If staged and working-tree versions differ, capture that distinction with `git diff --cached --binary` and `git diff --binary`, restricted to the same scope. Judge the assembled current version unless the caller asks for the staged version.

Confirm each requested ref resolves. Freeze the selected diff, file contents, and necessary context in a temporary review artifact without changing the source index or working tree. Record the base and head commit IDs where applicable and the included paths. Check that the captured inputs did not change during collection; refresh the artifact if they did. Every reviewer receives the same artifact. An empty committed diff does not exclude local edits, untracked files, named-file reviews, or design text. If the resolved target has no reviewable content, report that before dispatch.

## Intent and spec

State the intended outcome in one paragraph from the request, commits, pull request, and code. Reviewers judge whether the work achieves that intent.

When the target is code in a workspace, find its originating spec, in this order:

1. Issue references in the commits or pull request, fetched per `docs/agents/issue-tracker.md` when that contract exists.
2. A path the caller passed.
3. A spec under `docs/`, `specs/`, or `.scratch/` matching the branch or feature.

Fold the spec into the intent. When none is found, use the PR description or user's stated requirements and label that source. Record "no requirements source" when neither is available and continue reviewing the code and standards.

## Standards

Read anything in the repository that documents how code should be written. Start with `CODING_STANDARDS.md`, `CONTRIBUTING.md`, root and nested `AGENTS.md` or `CLAUDE.md`, and relevant documentation under `docs/`. Follow applicable links from these indexes to the documents that own the rules, including review conventions, accepted ADRs, and repository invariants. Record the sources and applicable rules. A list of filenames is not standards collection.

For a workspace containing several repositories, include workspace-wide sources and each member's scoped instructions from its reviewed checkout. Preserve the documented precedence and absolute source paths. Read caller-supplied review lenses in full. Report an unavailable required source as a coverage gap. Add the [smell baseline](smell-baseline.md) as a fallback for undocumented code-quality concerns.

A documented standard overrides the baseline and the bundled lenses where they disagree. Skip rules tooling already enforces.

Skip this step for a design target with no workspace.
