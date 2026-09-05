---
name: no-comments
description: "Use when the user asks to audit or remove code comments, suppressions, or documented workarounds, or a review-preparation workflow finds that they obscure the diff or need enforceable constraints."
---

# No comments

Spawn Comment Sicko. Act on accepted findings.

Authoring agents defend comments. Defer to Comment Sicko's fresh perspective.

## Scope

Use the caller's files or diff. Otherwise use the current diff against the base branch, default `main`, including the working tree. Before dispatch, freeze the fence: the resolved merge-base SHA, explicit file list, and working-tree status. A moving base never widens it.

When the caller requires behavior-preserving cleanup, apply that constraint to every step and delegate. Report findings that need behavior changes or removal of behavior-relevant constraints instead of applying them.

## Steps

1. Dispatch the registered `comment-sicko` subagent. Pass the frozen merge-base SHA and file list. Do not restate its rules.
2. Inspect its report and diff. Compare the edited paths and working-tree state with the fence. Restore only subagent-introduced scope escapes; preserve every pre-existing user change.
3. Reject application-code edits, scope escapes, exception-protected deletions, misstated `MUST KILL` reasons, and flags that treat kept intentional code as guilty. Reshape flags on our-code surprises stay actionable. Do not restore those comments. A keep survives only with proof it is about something we cannot change. Audit missed scoped lint and TypeScript suppressions. Correctness or safety suppressions stay actionable `MUST KILL`s. Restore deletions only with exact exceptions and scoped proof. Resolve Comment Sicko's pending evidence questions and investigate thin `IMPORTANT` or `do not remove` claims through [how](../how/SKILL.md) or [why](../why/SKILL.md) before accepting the affected kills or keeps. The parent dispatches these investigations and decides from their evidence. If a kill is ambiguous, do not restore. If a keep is refuted or still ambiguous, delete it. Revert and rerun one rejected report with the exact rejection and remaining scope. A second invalid report disables the subagent for this pass; finish the comment audit directly.
4. Fix trivial accepted flags directly by deleting a dead path, dropping a parameter, or using the real API. If any fix needs a shape, run the [architect](../architect/SKILL.md) skill once for the accepted set and surrounding code. Stop at the sketch. Architect shapes. Step 5 implements.
5. Implement the smallest root-cause fix in scope. Remove every named workaround. If the root cause is out of scope, land the smallest in-scope fix and report the rest open. The [principle-fix-root-causes](../principle-fix-root-causes/SKILL.md) and [principle-redesign-from-first-principles](../principle-redesign-from-first-principles/SKILL.md) skills guide intent only: fix real causes, redesign as if requirements always existed, never bolt on symptom guards. Neither authorizes widening the fence nor fixing instances outside it.
6. Constraint comments say `do not remove`, `do not change wording`, or `talk to X before changing`. Leave keeps about things we cannot change. Offer the cheapest in-scope type, runtime, test, or CI lint. Wait for interactive approval. Unattended and eval require caller pre-approval. If approved, encode then delete. Otherwise delete, report the constraint open, and sketch out-of-scope work.
7. Report the deletion count, restored comments, reruns, architect sketch, fixes, encoding offers, encodings, unenforced constraints, and other open work.
