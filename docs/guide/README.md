# The ayvbrg-stack guide

![Ayushman points down a road past signposts reading plan, build, verify and ship while his six agents march beside him under an ayvbrg-stack arch.](./images/overview.jpg)

This guide shows how I use ayvbrg-stack day to day, so you can copy the parts that fit your work. I describe the goal and how I'll know it's done, and I let the agents do the rest. I keep three things for myself: product decisions, the gates I set, and the final merge.

Read the pages in order the first time. After that, each page stands alone.

1. [Set up ayvbrg-stack](01-setup.md). Install the skills, choose models, and lay out a workspace.
2. [Route work through `/ayvbrg-mode`](02-ayvbrg-mode.md). Give it a goal and a check, and let it pick a playbook.
3. [Understand before you change](03-understand.md). Get explanations you can follow, with `/how`, `/why`, `/recall`, `/bro`, and `/ketchup`.
4. [Plan and grill](04-plan-and-grill.md). Turn an idea into a draft plan, settle its decisions in a grilling session, and write the spec and tickets.
5. [Build with delegates](05-build.md). The parent agent writes briefs, other models write the code, and the parent accepts only what it reruns.
6. [Verify and ship](06-verify-and-ship.md). Prove behavior on the real app, open small PRs, and babysit them to ready.
7. [Run a whole plan](07-dispatch.md). `dispatch plan <plan-id>` runs every ticket to one verified integration PR.
8. [Remember and correct](08-memory-and-corrections.md). Turn each repeated mistake into memory, a rule, or a check.
9. [How ayvbrg-stack differs from pstack](09-vs-pstack.md). What I kept from pstack, and what I changed and why.
10. [Recipes and pitfalls](10-recipes-and-pitfalls.md). Prompts to copy and mistakes to skip.
11. [Pick a writing skill](11-writing.md). Which of `technical-writing`, `write-docs`, `write-prose`, `write-summary`, and `unslop` fits the text you are writing.
12. [Hooks](12-hooks.md). What each hook does in a session, the rules ayvbrg-stack configures, and how to add and test your own.
13. [Design UI](13-design-ui.md). Brief the screen, reuse what the product has, compare three working directions, then polish, stress-test, and record the winner.

When you can't tell which skill fits, ask [`/ayvbrg-help`](../../skills/ayvbrg-help/SKILL.md). It answers and hands you a prompt to send. It doesn't start the work.

```text
/ayvbrg-help give me the prompt to take over this stale PR and get it green
```

## The whole loop on one page

```mermaid
flowchart LR
    A[Idea or ticket] --> B[plan-add]
    B --> C{Decisions open?}
    C -->|yes| D[grill-with-docs]
    D --> E{Several implementers?}
    C -->|no| E
    E -->|yes| P[plan-write]
    P --> F[dispatch plan]
    E -->|no| F
    F --> G[Delegates build each ticket]
    G --> H[Swarm verifies each ticket]
    H --> I[One integration PR]
    I --> J[Babysit to ready]
    J --> K[You merge]
    K --> L[plan-sync, plan-retro, correct]
    L -.lessons.-> B
```

Small tasks skip the plan. You type `/ayvbrg-mode` with a goal, and the same playbooks run inside one session.

## If you only remember one thing

Give the agent a goal and a check that can pass or fail:

```text
/ayvbrg-mode the export writes duplicate rows when a retry lands mid-run. repro first, then fix. done means the retry test passes and a real export has no duplicates.
```

## Prompts to copy

```text
/ayvbrg-mode read this ticket and its thread. find the root cause, repro first, then fix. don't merge.
```

```text
/plan-add <your idea>, then /grill-with-docs, then /ayvbrg-mode dispatch plan <plan-id>
```

```text
/ayvbrg-help which skill should I use to review this branch?
```

Next: [Set up ayvbrg-stack](01-setup.md).
