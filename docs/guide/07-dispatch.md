# Run a whole plan

![Perry hands numbered tickets from a full-send board to the agents while Ayushman watches with his coffee.](./images/07-dispatch.jpg)

One prompt runs a whole plan:

```text
/ayvbrg-mode dispatch plan resume-uploads. done means green CI and a recording of the real flow. no merge.
```

For a plan with one PR, `dispatch plan <slug>` runs the [Full-stop](../../skills/ayvbrg-mode/playbooks/full-stop.md) playbook. When your request grants merges, it runs [Full-send](../../skills/ayvbrg-mode/playbooks/full-send.md) instead. The two playbooks share every step except the last: Full-stop stops at a verified PR for you to merge, and Full-send merges.

For a plan with several PRs, it runs [Autopilot-stack](../../skills/ayvbrg-mode/playbooks/autopilot-stack.md), or [Autopilot-full](../../skills/ayvbrg-mode/playbooks/autopilot-full.md) when your request grants merges. Each PR gets one owner, who works through that PR's tickets and returns the evidence for each box.

## The ticket queue for one PR

```mermaid
flowchart TD
    A[Claim the plan, set it to open] --> B[Create the integration branch from trunk]
    B --> C[Frontier: tickets whose blockers are all done]
    C --> D1[Fresh implementer, own worktree]
    C --> D2[Fresh implementer, own worktree]
    D1 --> E1[Swarm verifies at the code-ready commit]
    D2 --> E2[Swarm verifies at the code-ready commit]
    E1 --> F[One merger at a time merges into the integration branch]
    E2 --> F
    F --> G{Tickets left?}
    G -->|yes| C
    G -->|no| H[Rebase on trunk, open one integration PR]
    H --> I[Independent verifiers on the PR head]
    I --> J[Babysit to green]
    J --> K{Full-send?}
    K -->|no| L[Stop at verified, report with ketchup]
    K -->|yes| M[Merge what the swarm verified]
```

The steps in words:

1. Your gates come first. A gate you state holds for the whole run.
2. The agent reads the spec and tickets and builds the ticket graph from their `blocked-by` links.
3. It creates one integration branch from trunk. It opens no PR until every ticket is done.
4. For each ticket on the frontier, a fresh implementer works in its own worktree and branch. The implementer rebases onto the integration tip, builds, cleans, and proves its work with a verify skill.
5. A swarm verifies each ticket once, at its code-ready commit. It blocks only for a problem it can show. A fresh implementer fixes the blockers.
6. One merger at a time merges a verified ticket into the integration branch. The ticket is marked `done`, and its commit is recorded in the decision trail.
7. The frontier refills, and the loop repeats.
8. The agent rebases the integration branch onto trunk, opens one PR, ready for review, and runs independent verifiers on that head.
9. Full-stop babysits the PR to green and stops. Full-send merges.

A plan with no tickets runs as one ticket, with `spec.md` as its brief.

## What to watch during the run

Each ticket shows its state and its PR. The decision trail in `artifacts/<slug>/decisions.tsv` records each commit, verdict, and choice the agents made without you. Read it when you come back.

When the same premise fails review twice, the agent stops and brings it to you. A third attempt on a broken premise wastes a round.

## Close the plan

```text
/ayvbrg-mode close plan resume-uploads
```

The [progress tracking rules](../../skills/ayvbrg-mode/references/progress-tracking.md) say how a plan ends. The agent checks each "Done when" line of the spec against the PRs, their reviews, and the rollout. It sets the plan to `done`, or leaves it `open` and logs what is missing and who owns it. It also saves the lessons that later tasks need to the brain.

## Prompts to copy

```text
/ayvbrg-mode dispatch plan shared-credit-pool. done means green CI and a recording of the real flow. no merge. report with /ketchup-video.
```

```text
/ayvbrg-mode pick up shared-credit-pool. full autopilot, one integration PR, no merge.
```

```text
/ayvbrg-mode dispatch plan shared-credit-pool with full-send. merge once the swarm verifies it.
```

```text
status? what is merged into the integration branch, and what is still running?
```

```text
where does plan shared-credit-pool stand? is the rollout read back in production?
```

Next: [Remember and correct](08-memory-and-corrections.md).
