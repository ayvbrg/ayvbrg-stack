---
description: GitHub alerts, attribution callouts, pull request titles and descriptions, and review threads. Fires before the first GitHub write of a session.
globs:
alwaysApply: false
---

# GitHub communication

Rules for agent-authored pull requests, reviews, comments, and replies. A
repository's instructions and pull request template override this file.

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

End every pull request description with:

```markdown
> [!NOTE]
> Changes authored by `<model-id>` via `<harness>`.
```

Put the final callout directly after the body with one blank line before it.
Post a review only after confirming the pull request head still equals the
reviewed SHA.

## Pull request titles

Inspect the repository instructions, recently merged pull requests, and Git
history. Follow the live repository convention. When no convention exists,
use `type(scope): summary` with an imperative lowercase summary, no trailing
period, and at most 72 characters.

Prefer the outcome over the mechanism:

```text
BAD  perf(server): negotiate permessage-deflate on the websocket
GOOD perf(server): cut websocket frame size by 70%+ with gzipping
```

Keep the title accurate to the full branch. A pull request title commonly
becomes the squash-merge commit subject.

## Pull request descriptions

Open with the problem from the user's request or originating issue, then state
the result. Do not lead with an implementation inventory.

```text
BAD  Removed contextual option builders from every new-thread entry point.
GOOD The new-worktree preference was ignored on existing worktrees. New threads now honor it.
```

Use the repository template when it exists. Otherwise use `Summary`,
`Verification`, and `Risks`. Include only implementation detail a reviewer
needs. Link governing issues, related pull requests, deployment dependencies,
migrations, environment changes, flags, and required ordering.

Keep the pull request description focused on the current problem, result,
verification, real risks, and required deployment context. Review threads and
commits hold finding-level history. Put a real risk near the top in the matching
alert. Open a ready pull request unless the user explicitly requests a draft.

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
