---
description: Drafting GitHub descriptions, reviews, comments, or replies, and handling review threads.
alwaysApply: true
---

# GitHub communication

Use [communication.md](communication.md) for writing guidance. Pull request delivery, titles, descriptions, and readiness use the [PR preparation reference](../skills/ayvbrg-mode/playbooks/opening-a-pr.md).

## Pull requests

Before creating or updating a PR, follow [PR preparation](../skills/ayvbrg-mode/playbooks/opening-a-pr.md) for conventional titles, plain-language bodies, model and harness attribution, one-concern scope, and GitHub-hosted visual evidence.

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

Keep the explanation outside the alert when the alert would swallow the whole message. Use one alert for one decision.

## Attribution

Resolve the authenticated login with `gh api user -q .login`. Use the acting model's real identifier and the current harness name.

End every agent-authored comment or reply with:

```markdown
> [!NOTE]
> MODEL: `<model-id>` via `<harness>`
```

End every review body or inline finding with:

```markdown
> [!NOTE]
> MODEL: `<model-id>` via `<harness>`
```

For pull request description attribution, see the [PR preparation reference](../skills/ayvbrg-mode/playbooks/opening-a-pr.md).

Put the final callout directly after the body with one blank line before it. Post a review only after confirming the pull request head still equals the reviewed SHA.

## Reviews and replies

Read every existing thread and its replies before posting. Keep one failure chain in one thread:

`````text
BAD  R-001: Preserve the current marker in the model-visible result
GOOD Preserve the current marker in the model-visible result
```


````text
BAD  R-002: Link candidate verification from the PR description
GOOD Link candidate verification from the PR description
```

```text
changed cause -> triggering input or state -> wrong outcome
`````

Name the wrong outcome. Include the trigger, impact, evidence, and smallest credible fix. Reuse the original thread when a finding remains open or reopens. Create a new thread only for a new failure chain.

After a fix, reply:

```text
Fixed in <sha>. <mechanism>. Verified by <check>.
```

After a refutation, reply:

```text
Refuted on <sha>. <evidence that breaks the failure chain>.
```

### Closing review threads

A request to address pull request feedback includes replies to comments and resolution of handled threads. A status-only request ends with inspection and a report.

Before declaring the feedback handled:

1. Confirm the pull request head still equals the reviewed SHA.
2. Re-read every unresolved thread and its replies on the latest head.
3. Fix and verify each valid finding, or refute it with evidence. Reply in the original thread, then resolve it. Leave uncertain or still-actionable findings open and report what blocks them.
4. For automated findings, use the repository's documented dismissal or suppression mechanism when native thread resolution does not clear the bot's ledger. Keep the evidence-backed reply in the thread and verify that the bot records the dismissal.
5. Re-read the pull request to prove no handled thread remains unresolved. Rerun failed review or lifecycle checks and monitor them on the latest head.

If a check still fails after its bot acknowledges the suppression, report the workflow defect with log evidence. Do not change correct application code only to silence a stale finding. Feedback is complete when every latest-head thread has a disposition, every handled thread is resolved, and relevant checks pass or have an evidenced external failure. Call out any human re-review still required to clear the pull request's review state.

When babysitting, track the latest pushed SHA and push time. Poll checks for that SHA and comments added or updated since the last push, while retaining unresolved older findings. Verify each bot finding against the source, fix real problems, and dismiss false positives with a written reason. Stay quiet when nothing is new. Finish only after the relevant bots and checks are green on the latest commit and no actionable finding remains, subject to the selected [Babysit mode](../skills/ayvbrg-mode/playbooks/babysit.md) and its blocker stop conditions.
