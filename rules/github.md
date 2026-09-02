---
description: GitHub alerts, attribution callouts, review voice, and review threads. Always applied.
globs:
alwaysApply: true
---

# GitHub communication

Rules for agent-authored reviews, comments, and replies. A repository's
instructions override this file. Pull request titles, descriptions, and
readiness live in `~/.agents/skills/ayvbrg-mode/playbooks/opening-a-pr.md`.

## Voice

Write every description, review, comment, and reply like a colleague who did
the work. State the outcome, the evidence, and the fix. Leave your workflow
out of it. The reader does not need to know where you ran things, what you
dispatched, or what your internal ledger calls the findings. If a sentence
describes your process instead of the code, delete it.

```text
BAD  I'm dispatching those against the detached `46f3203c` worktree, with the five previously open ledger findings (`R-001`, `R-003`, `R-007`) explicitly queued for retest.
GOOD Retested the five open findings on the latest head. Two still fail and are answered in their threads; the other three pass.
```

## Alerts

Use a GitHub alert only for a bounded status, risk, or required action:

- `[!NOTE]` adds context that changes how to read the message.
- `[!IMPORTANT]` marks a required action or precondition.
- `[!WARNING]` marks a probable regression or operational risk.
- `[!CAUTION]` marks a security, data-loss, outage, or destructive blocker.

Every line in the alert, including blank lines, stays inside the blockquote:

```markdown
> [!WARNING]
> **Medium risk**
>
> Touches request-time authentication. A bad fallback would reject live users.
```

Keep the explanation outside the alert when the alert would swallow the whole
message. Use one alert for one decision.

## Attribution

Resolve the authenticated login with `gh api user -q .login`. Use the acting
model's real identifier and the current harness name.

End every agent-authored comment or reply with:

```markdown
> [!NOTE]
> Posted by `<model-id>` via `<harness>` on behalf of @<github-user>.
```

End every review body or inline finding with:

```markdown
> [!NOTE]
> Reviewed by `<model-id>` via `<harness>` on behalf of @<github-user> for commit `<full-sha>`.
```

Pull request description attribution lives in
`~/.agents/skills/ayvbrg-mode/playbooks/opening-a-pr.md`.

Put the final callout directly after the body with one blank line before it.
Post a review only after confirming the pull request head still equals the
reviewed SHA.

## Reviews and replies

Read every existing thread and its replies before posting. Keep one failure
chain in one thread:

```text
changed cause -> triggering input or state -> wrong outcome
```

Name the wrong outcome. Include the trigger, impact, evidence, and smallest
credible fix. Reuse the original thread when a finding remains open or
reopens. Create a new thread only for a new failure chain.

After a fix, reply:

```text
Fixed in <sha>. <mechanism>. Verified by <check>.
```

After a refutation, reply:

```text
Refuted on <sha>. <evidence that breaks the failure chain>.
```

### Closing review threads

A request to address or fix pull request feedback, or to babysit a pull
request, authorizes the full thread-closing loop for that pull request. Do not
ask for separate confirmation before posting replies or resolving handled
threads.

This task-scoped authorization overrides the normal GitHub write pause in
`communication.md` for these replies and resolutions only. It does not
authorize merging, dismissing a human review, or making unrelated pull request
writes.

Before declaring the feedback handled:

1. Confirm the pull request head still equals the reviewed SHA.
2. Re-read every unresolved thread and its replies on the latest head.
3. Fix and verify each valid finding, or refute it with evidence. Reply in the
   original thread, then resolve it. Leave uncertain or still-actionable
   findings open and report what blocks them.
4. For automated findings, use the repository's documented dismissal or
   suppression mechanism when native thread resolution does not clear the
   bot's ledger. Keep the evidence-backed reply in the thread and verify that
   the bot records the dismissal.
5. Re-read the pull request to prove no handled thread remains unresolved.
   Rerun failed review or lifecycle checks and monitor them on the latest head.

If a check still fails after its bot acknowledges the suppression, report the
workflow defect with log evidence. Do not change correct application code only
to silence a stale finding. Feedback is complete when every latest-head thread
has a disposition, every handled thread is resolved, and relevant checks pass
or have an evidenced external failure. Call out any human re-review still
required to clear the pull request's review state.

When monitoring a pull request, verify automated findings against the source,
separate real CI failures from evidenced infrastructure flakes, and stay quiet
when nothing changed.
