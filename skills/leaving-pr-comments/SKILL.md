---
name: leaving-pr-comments
description: Use whenever leaving comments on GitHub.
---

# Leaving PR Comments

Prefix every agent-authored comment left on the user's behalf with this GitHub note callout:

```md
> [!NOTE]
> 🤖 **<model> responding on behalf of <user>**

Actual comment starts here.
```

Use the human-readable name of the model that wrote the comment, as reported by the harness, runtime info, or model catalog, and the user's name or GitHub login. Treat models reported by the harness as public by default; do not omit or replace a known model name because it is newer than your training cutoff or unfamiliar.

Use the harness name alone only when the harness does not expose a model name. Do not guess or substitute another model's name.

Before posting, check the entire comment, including quoted text and attachments, for secrets and private details.

Keep the attribution inside the note and the actual reply outside it. The context line must start with the robot emoji. Do not add a horizontal rule, Setext underline, heading, signature footer, or a second attribution.

Apply this format to top-level PR comments, inline review comments, replies to bots or reviewers, and written explanations used before resolving or dismissing feedback. Do not add it to PR descriptions, commit messages, or text the user explicitly asked to post verbatim without attribution.

Write the comment itself in a direct style:

- Lead with the conclusion.
- Cite the relevant code, behavior, check, or reproduction.
- Keep it concise and avoid filler, canned thanks, or status narration.
- Distinguish verified facts from judgment.

Write for a reader who did not see this conversation. State the problem, the result, and the evidence they need to assess it. Include technical detail when it explains a consequence or supports a claim. Omit internal task narration. Use verified links, paths, and revisions that the recipient can access. Explain local decisions when their source files are inaccessible instead of citing a local path or ADR number. Use the `unslop` skill for prose style.

Preview the final Markdown before posting so quoting and blank lines render as shown. After posting, verify that GitHub returned the comment or review URL. Resolve a review thread only after its response was posted successfully.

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

## Reviews and replies

Read every existing thread and its replies before posting. Post a review only after confirming the pull request head still equals the reviewed SHA. Keep one failure chain in one thread:

```text
changed cause -> triggering input or state -> wrong outcome
```

Name the wrong outcome. Include the trigger, impact, evidence, and smallest credible fix. Reuse the original thread when a finding remains open or reopens. Create a new thread only for a new failure chain. Consolidate related findings and follow up in the original thread.

After a fix, reply:

```text
Fixed in <sha>. <mechanism>. Verified by <check>.
```

After a refutation, reply:

```text
Refuted on <sha>. <evidence that breaks the failure chain>.
```

## Closing review threads

A request to address pull request feedback includes replies to comments and resolution of handled threads. A status-only request ends with inspection and a report.

Before declaring the feedback handled:

1. Confirm the pull request head still equals the reviewed SHA.
2. Re-read every unresolved thread and its replies on the latest head.
3. Fix and verify each valid finding, or refute it with evidence. Reply in the original thread, then resolve it. Leave uncertain or still-actionable findings open and report what blocks them.
4. For automated findings, use the repository's documented dismissal or suppression mechanism when native thread resolution does not clear the bot's ledger. Keep the evidence-backed reply in the thread and verify that the bot records the dismissal.
5. Re-read the pull request to prove no handled thread remains unresolved. Rerun failed review or lifecycle checks and monitor them on the latest head.

If a check still fails after its bot acknowledges the suppression, report the workflow defect with log evidence. Do not change correct application code only to silence a stale finding. Feedback is complete when every latest-head thread has a disposition, every handled thread is resolved, and relevant checks pass or have an evidenced external failure. Call out any human re-review still required to clear the pull request's review state.

When babysitting, track the latest pushed SHA and push time. Poll checks for that SHA and comments added or updated since the last push, while retaining unresolved older findings. Verify each bot finding against the source, fix real problems, and dismiss false positives with a written reason. Stay quiet when nothing is new. Finish only after the relevant bots and checks are green on the latest commit and no actionable finding remains, subject to the selected Babysit mode of the `ayvbrg-mode` skill and its blocker stop conditions.
