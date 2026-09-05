---
description: Drafting messages for people outside the current session, including PR descriptions, reviews, comments, commit messages, and Slack posts.
alwaysApply: true
---

# Communication

Apply this rule to messages for people outside the current session. Replies to the user in this chat are outside its scope.

## Every outbound message

Write for a reader who did not see this conversation. State the problem, the result, and the evidence they need to assess it. Include technical detail when it explains a consequence or supports a claim. Omit internal task narration.

Use verified links, paths, and revisions that the recipient can access. Explain local decisions when their source files are inaccessible instead of citing a local path or ADR number.

Use [unslop](../skills/unslop/SKILL.md) for prose style. Before sending or publishing, follow [authorization.md](authorization.md).

## GitHub

Read [github.md](github.md) when drafting a GitHub description, review, comment, or reply. It owns GitHub alerts, attribution, and review-thread handling. PR titles, descriptions, and readiness use the [PR preparation reference](../skills/ayvbrg-mode/playbooks/opening-a-pr.md).

## Slack

Read [authorization.md](authorization.md) before access. A handoff states the outcome, links the source of truth, and names any action the recipient needs to take. Post in the existing thread when the work already has one.

End each agent-authored Slack message with the acting model's actual identifier:

```markdown
- _Posted by `<model-slug>`_
```

## Issue and review comments

Consolidate related findings and follow up in the original thread. After a fix, state what changed and how you verified it. For a refutation, give the evidence that disproves the finding.
