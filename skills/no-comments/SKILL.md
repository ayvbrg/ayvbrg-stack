---
name: no-comments
description: "Use to clean comments, suppressions, and documented workarounds from task changes before submitting them for review, or when the user explicitly requests comment cleanup. Do not invoke for review-only tasks."
---

# No comments

Check eligibility before spawning Comment Sicko. Act on accepted findings.

Run on the task's changes before submitting them for review, including documentation and configuration changes. A review-only request, including reviewing an existing PR, does not invoke this skill or Comment Sicko. Ordinary document prose and agent instructions are not code comments.

Comments explain how to use a thing, mostly at function declarations, rather than narrating each line of behavior. Keep useful usage documentation beside the code and move or update it when the code moves or its contract changes. Comment Sicko owns the cleanup exceptions.

## Scope

Use the caller's files or diff. Otherwise use the current diff against the base branch, default `main`, including the working tree. Before dispatch, freeze the fence: the resolved merge-base SHA, explicit file list, and working-tree status. A moving base never widens it.

When the caller requires behavior-preserving cleanup, apply that constraint to every step and delegate. Report findings that need behavior changes or removal of behavior-relevant constraints instead of applying them.

Preserve the caller's edit ownership. When implementers own application-code edits, dispatch accepted code fixes to them instead of applying those fixes in the coordinating agent. Comment Sicko owns only its scoped comment edits.

A completed pass covers its resulting diff. Reuse it only while the scope, base, and resulting diff remain unchanged; otherwise repeat cleanup for the affected scope before review.

## Steps

1. Inspect the scoped changes. If the changes contain no eligible code, comments, or suppressions, skip Comment Sicko, record the empty eligible scope, and finish this pass. Determine eligibility from content, including code examples and configuration comments, not file extensions alone. Otherwise dispatch the registered `comment-sicko` subagent for implementation cleanup or explicitly requested comment cleanup. Pass that purpose, the frozen merge-base SHA, and eligible file list. Do not restate its rules.
2. Inspect its report and diff. Compare the edited paths and working-tree state with the fence. Restore only subagent-introduced scope escapes; preserve every pre-existing user change.
3. Reject application-code edits, scope escapes, exception-protected deletions, misstated `MUST KILL` reasons, and flags that treat kept intentional code as guilty. Reshape flags on our-code surprises stay actionable. Do not restore those comments. A keep survives when evidence supports one of Comment Sicko's exceptions, including useful usage documentation for internal functions. External constraints are required for workaround explanations, not for usage documentation. Audit missed scoped lint and TypeScript suppressions. Correctness or safety suppressions stay actionable `MUST KILL`s. Restore deletions only with exact exceptions and scoped proof. Resolve Comment Sicko's pending evidence questions and investigate thin `IMPORTANT` or `do not remove` claims through [how](../how/SKILL.md) or [why](../why/SKILL.md) before accepting the affected kills or keeps. The parent dispatches these investigations and decides from their evidence. If a kill is ambiguous, do not restore. If a keep is refuted or still ambiguous, delete it. Revert and rerun one rejected report with the exact rejection and remaining scope. A second invalid report disables the subagent for this pass; finish the comment audit directly.
4. Resolve trivial accepted flags by deleting a dead path, dropping a parameter, or using the real API, following the caller's edit ownership. If any fix needs a shape, run the [architect](../architect/SKILL.md) skill once for the accepted set and surrounding code. Stop at the sketch. Architect shapes. Step 5 implements.
5. Implement the smallest root-cause fix in scope. Remove every named workaround. If the root cause is out of scope, land the smallest in-scope fix and report the rest open. The [Fix root causes](../principles/references/fix-root-causes.md) and [Redesign from first principles](../principles/references/redesign-from-first-principles.md) references guide intent only: fix real causes, redesign as if requirements always existed, never bolt on symptom guards. Neither authorizes widening the fence nor fixing instances outside it.
6. Constraint comments say `do not remove`, `do not change wording`, or `talk to X before changing`. Leave keeps about things we cannot change. For a constraint within the caller's scope, implement the cheapest suitable type, runtime, test, or CI lint, then delete the comment. If enforcement would change behavior or files outside the caller's scope, preserve or report the constraint as open and sketch the follow-up work.
7. Report the deletion count, restored comments, reruns, architect sketch, fixes, encoding offers, encodings, unenforced constraints, and other open work. Identify the final scope, base, and resulting diff so the caller can determine whether the pass remains reusable.
