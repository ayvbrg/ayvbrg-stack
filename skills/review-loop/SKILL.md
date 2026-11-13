---
disable-model-invocation: true
name: review-loop
description: "Run the bounded review-and-fix loop that implementation playbooks and Autopilot use before delivery, or use for an explicit review-loop request. Ordinary code and PR reviews use Interrogate directly."
---

# Review loop

Make completed code changes more correct before, or sometimes after, filing a PR. The [Review loop playbook](../ayvbrg-mode/playbooks/review-loop.md) decides when a workflow runs this skill and at what depth. The loop runs once the scope is integrated and verified, before delivery or merging. The owner of the delivered scope runs it; ticket workers return their candidates to that owner.

[Interrogate](../interrogate/SKILL.md) owns the actual review, rubrics, coverage requirements, reviewer panel, and lead judgment. This skill owns the rounds, accepted fixes, and stopping point. Keep changes minimal and push back on unsupported findings. A review-only request remains read-only; applying fixes requires the caller's implementation authorization.

## Budget

- Depth is `single` or `panel`. The caller sets it and it stays fixed for the loop. Use `panel` when the caller names none.
- At most three rounds total unless the user explicitly changes the budget. The initial review is round one; at `panel` depth both adversarial assessments together form one round.
- Round one covers the whole completed scope. Later rounds check changed behavior, affected dependencies, open findings, and material coverage gaps.
- Stop early when the current behavior is approved and only optional suggestions remain. Declined nits and prose or format-only corrections need no new round.
- Keep a ledger of stable finding ID, severity, lead category, response, evidence, and candidate last checked. Retain the coverage record and round count across resumes. Record actual models and usage only when exposed.

## 1. Freeze the completed scope

Run `git status --short` in each affected repository. Preserve unrelated work and restrict the change paths when they separate cleanly. Resolve ambiguous ownership before including it.

Supply the original intent, spec, all scoped tickets and acceptance criteria, scope exclusions, and verification results. Refresh relevant remote refs and resolve PR heads and actual base branches with `gh pr view`. For local work, use the merge-base with the intended target; without a remote, use the caller's base or `HEAD` for uncommitted changes only. Record each repository's absolute path, fixed base, candidate head and uncommitted contents, scoped paths, and diff command. Use the same base and command throughout the loop, including relevant staged, unstaged, and untracked work.

For a stack, use the root's original base through the assembled tip, not just the last PR's own diff. For multiple repositories or independent branches, supply every candidate and the producer and consumer revisions needed to assess their combined behavior. Retain the original change range if earlier pieces already landed; an empty diff against today's trunk is not a whole-scope review.

Run the covering checks before review. Fix failures caused by this change and identify missing or pre-existing failures in the brief. Collect outstanding writers and establish their release before freezing the candidates. Keep the reviewed scope unchanged while reviewers run.

## 2. Review through Interrogate

Invoke Interrogate on the frozen complete scope: **adversarial mode** at `panel` depth, **single-reviewer mode** with the `review-loop reviewer` role from the [shared model table](../ayvbrg-mode/references/delegates.md) at `single` depth. When that role's model cannot run, report the blocker and leave the review INCOMPLETE; a session override is the only substitute. Supply the same intent, sources, candidates, checks, and prior ledger to its reviewers. Require independent assessments and coverage records under Interrogate's existing rules. Its lead judgment returns one combined verdict and dispositions. An earlier ticket review, owner loop, or Swarm result is supporting evidence, not a substitute for this final review.

Include this direction in the review brief alongside Interrogate's inputs:

```text
Review only. Do not edit, commit, push, publish comments, or start subagents.
Repos, bases, candidate heads, paths, and diff commands: <recorded scope>
Intent and scoped requirements: <intent, spec, all tickets>
Out of scope: <exclusions> Checks: <results and revision limits>
Read surrounding code. Find bugs, broken callers, mismatches with intent,
and code, tests, or guards the intent does not need. Hold recommendations
to the smallest justified change. Include style only when it hides a defect.
For rechecks: <prior coverage, ledger, and changes since the previous round>.
Retain stable finding IDs and mark prior IDs resolved or still open with evidence.
```

The coordinator invokes Interrogate; the read-only restriction above applies to each dispatched reviewer. Delegate owns model selection and lifecycle. In T3, each delegated review or recheck is a fresh `delegate_task`, not a thread message. Wait through the host's completion mechanism. Missing, failed, or timed-out assessments are not approval and do not reset the budget.

## 3. Answer findings

Check each claim and severity yourself against the intent and evidence, using Interrogate's lead judgment. For a review-only request, return the assessment without entering fix rounds.

- **Agree.** Assign the implementation owner the smallest accepted fix, affected checks, and a hold on pushes and publication until the loop passes. Prefer deleting or narrowing code before adding a lock, cache, helper, wrapper, option, or compatibility path. Add one focused regression test when required behavior needs it and it would fail without the fix.
- **Disagree.** State why with a file location, test, or observed result. Keep the counterevidence in the ledger; change correct code only for a justified requirement, not to obtain approval.
- **Optional or out of scope.** Decline in one line with the reason and record useful follow-ups. Extra compatibility, speculative callers, and small unmeasured performance costs do not justify expanding the change. Rare but demonstrated security or data-loss defects remain actionable.

Update the ledger and rerun affected checks after fixes. Compare `git diff --shortstat <base> -- <paths>` before and after, accounting for scoped untracked files separately. If the diff grew, first look for unnecessary code to delete or conditions to narrow. Retain additions needed for correctness or required coverage and explain their cost.

## 4. Recheck only what needs it

Start another Interrogate round only when budget remains and a material finding or coverage gap is open, behavior changed, or prior approval does not cover the current behavior. Send the original brief, the same full-scope diff, the ledger with fixed, disputed, and declined items plus evidence, and the change since the previous round.

Reuse coverage only after checking its source, candidate, dependencies, and applicability. Missing baseline coverage must be completed within the remaining budget or reported INCOMPLETE. A base or contract change invalidates affected coverage; it does not restart the count. A minor fix needs affected verification, not another full Swarm unless its verification policy requires one.

## 5. Stop and return to the caller

Pass when Interrogate's completed assessments cover the current behavior, no Act On finding remains open, and the coordinator has no unresolved material concern. A nits-only result can pass when these conditions hold. A material gap means INCOMPLETE; complete coverage with unresolved blockers means CHANGES.

If a material finding stays disputed after two substantive replies, or the budget ends without a pass, show the remaining claim and counterevidence in a few lines and report the decision or evidence needed. Budget exhaustion, silence, and missing reviewers are not approval.

Do not push reviewed candidates while the loop runs. Return approved candidates to the calling playbook's publication or merge workflow; the loop grants no new publication, merge, deployment, or production permissions. Later behavior or dependency changes require affected rechecks within the remaining budget or an explicit new budget before final delivery.

Report the verdict, reviewed revisions, rounds, actual reviewers, fixed and declined findings with reasons, diff growth when measured, verification, and remaining gaps. Keep this in the existing task record rather than creating another tracker.
