---
name: leaving-pr-comments
description: Use whenever leaving comments on GitHub.
---

# Leaving PR Comments

## Attribution

Prefix every agent-authored comment left on the user's behalf with this GitHub note callout:

```md
> [!NOTE]
> 🤖 **<model> responding on behalf of <user>**

Actual comment starts here.
```

- `<model>` is the human-readable name of the model that wrote the comment, as the harness, runtime info, or model catalog reports it. Treat reported models as public, including ones newer than your training cutoff or unfamiliar. Use the harness name only when it exposes no model name; never guess or substitute another model.
- `<user>` is the user's name or GitHub login.
- The attribution line starts with the robot emoji and is the only attribution. The reply sits outside the note, with no horizontal rule, Setext underline, heading, or signature footer.
- Apply it to top-level PR comments, inline review comments, replies to bots or reviewers, and explanations written before resolving or dismissing feedback. Leave it off PR descriptions, commit messages, and text the user asked to post verbatim without attribution.

## Writing the comment

Write for a reader who did not see this conversation, in [unslop](../unslop/SKILL.md) style:

- Lead with the conclusion, then the problem, the result, and the evidence (code, behavior, check, or reproduction) they need to assess it.
- Include technical detail when it explains a consequence or supports a claim. Distinguish verified facts from judgment.
- Cut filler, canned thanks, status narration, and internal task narration.
- Use verified links, paths, and revisions the recipient can access. When a local decision's source is inaccessible, explain the decision instead of citing a local path or ADR number.

Before posting, check the whole comment, including quoted text and attachments, for secrets and private details, and preview the final Markdown so quoting and blank lines render as shown. After posting, confirm GitHub returned the comment or review URL.

## Alerts

Use a GitHub alert only for a bounded status, risk, or required action, one alert per decision, with the explanation outside it when it would swallow the message:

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

## Reviews and replies

Read every existing thread and its replies before posting, and post a review only while the PR head still equals the reviewed SHA. Keep one failure chain per thread:

```text
changed cause -> triggering input or state -> wrong outcome
```

Name the wrong outcome, with the trigger, impact, evidence, and smallest credible fix. Reuse the original thread when a finding stays open or reopens, and consolidate related findings there; open a new thread only for a new failure chain.

After a fix, reply:

```text
Fixed in <sha>. <mechanism>. Verified by <check>.
```

After a refutation, reply:

```text
Refuted on <sha>. <evidence that breaks the failure chain>.
```

## Closing review threads

A request to address PR feedback includes replying and resolving handled threads; a status-only request ends with inspection and a report.

1. Confirm the PR head still equals the reviewed SHA, and re-read every unresolved thread and its replies on it.
2. Fix and verify each valid finding, or refute it with evidence. Reply in the original thread, then resolve it once the reply posted. Leave uncertain or still-actionable findings open and report what blocks them.
3. When native resolution does not clear an automated finding from the bot's ledger, use the repository's documented dismissal or suppression mechanism, keep the evidence-backed reply in the thread, and verify the bot records the dismissal. If a check still fails after the bot acknowledges it, report the workflow defect with log evidence and leave correct application code as it is.
4. Re-read the PR to prove no handled thread is unresolved. Rerun failed review or lifecycle checks and monitor them on the latest head.

**Complete when:** every latest-head thread has a disposition, every handled thread is resolved, and relevant checks pass or have an evidenced external failure. Call out any human re-review still needed to clear the review state.

## Babysitting

Track the latest pushed SHA and push time. Poll checks for that SHA and comments added or updated since the push, keeping unresolved older findings. Verify each bot finding against the source, fix real problems, dismiss false positives with a written reason, resolve a thread only after its reply posted, and stay quiet when nothing is new. Finish when the relevant bots and checks are green on the latest commit with no actionable finding left, subject to the selected Babysit mode of the `ayvbrg-mode` skill and its blocker stop conditions.
