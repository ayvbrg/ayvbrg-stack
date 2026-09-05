---
name: principle-never-block-on-the-human
description: "Use when deciding whether to ask the user before reversible work, available facts support an execution choice, or a workflow must keep progressing while the user supervises asynchronously."
disable-model-invocation: true
---

# Never block on the human

The human supervises asynchronously. Make reasonable decisions, proceed, and let the human correct course after review. Code is cheap. Waiting is expensive.

**Why:** Every permission pause stalls the pipeline and makes the human the bottleneck. Since code changes are reversible and reviewable, a wrong decision usually costs less than blocking.

**Pattern:**

- **Proceed, then present.** Do the work, show the result. Don't ask "should I do X?" Do X, explain why.
- **Ask when intent is unclear.** Ask only when you cannot infer intent from context.
- **Make the system self-healing.** When you notice a problem, log it and fix it in the next round.
- **Supervision is async.** The human reviews plans, diffs, and changes on their own schedule. Design workflows so review can follow execution.
- **Code is cheap, attention is scarce.** A wrong implementation costs minutes to fix. A blocked agent costs the human's attention to unblock.

**Boundaries:**

- Follow [Authorization](../../rules/authorization.md) for Git delivery, external messages, deployments, and destructive actions. Carry out existing grants directly; ask only for a target or action they do not cover.
- **Reversible actions** (write code, edit notes, split tasks) should proceed without blocking.
- **Product direction** comes from the human; *execution* should not block.
