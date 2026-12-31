---
name: ayvbrg-plan
description: "Plan: write, report on or close planned work in brain/plans/. Use when a settled design should become a spec and tickets, when a plan's work is finished or abandoned, and when the user asks what is planned, open or blocked."
---

# Ayvbrg plan

A plan is `brain/plans/<slug>/spec.md`. Work with several phases or PRs adds `tickets/<NN>-<slug>.md`. The slug is a few lowercase, hyphenated words in the user's terms, and it never changes. [Brain](../brain/SKILL.md) finds the project's `brain/` and owns its link and index rules.

When the workspace has `docs/agents/playbooks/ayvbrg-plan.md`, read it too. Its rules win.

## Write

The plan is the deliverable. Stop before any code.

1. **Size it.** When the change is one or two files with an obvious approach, say it needs no plan and stop.
2. **Search** `brain/plans` for each distinctive word of the request. Update a plan that has the same intent instead of adding one.
3. **Settle what is open.** Look up facts. Run a prototype for a question an experiment can answer. Ask the user only for product, money and preference calls, and run [grill-with-docs](../grill-with-docs/SKILL.md) when several are open.
4. **Write `spec.md`** with [to-spec](references/to-spec.md).
5. **Cut the PRs** in the spec's `## PRs` table, in the order they land. One PR is one change with its own proof. PRs that don't depend on each other branch from trunk. Give each a live check: a real run with a stated scenario and pass condition, because tests alone leave a PR unverified. When speed or cost matters, add the metric, the trunk baseline measured first, and the number that fails.
6. **Write the tickets** with [to-tickets](references/to-tickets.md) when there are several phases or PRs. A PR with one phase has one ticket, and a PR's last ticket carries its live check.
7. **Rebuild the index** until the script prints nothing, and commit the plan, both as Brain's Save section says.

Both references stop to check with the user: the test seams before you write the spec, and the ticket breakdown before you write the tickets. Wait for each answer. In a run the user left unattended, choose, and list both choices in the reply.

**Reply:** the plan's path, the PRs with what each waits for, and what stays unproven. Building starts when the user says `dispatch plan <slug>`.

## Report

Read the plans and tickets in question, and check each PR with `gh pr view <url> --json state,mergedAt,reviewDecision,statusCheckRollup`. Report live state over what the files say, name who or what each wait is on, and change nothing.

## Close

1. **Check the evidence** for each line of `## Done when`. A merged PR proves the merge. A deploy needs the running revision, and a behavior needs a run against it.
2. **Read the review bodies** of every merged PR, approvals included. List each item still open, with who takes it.
3. **Set the state.** `done` needs evidence for every line, or the user's acceptance, recorded in the Log with what stays unverified. `dropped` needs the reason in the Log. Otherwise leave the plan `open`, and log what is missing and who owns it.
4. **Keep the lessons.** Save what a later task needs through Brain's Save section. Search `brain/memories` for the slug and its PRs, and correct any entry the final result disproved.
5. **Clean up.** Rebuild the index, commit, and remove the plan's worktrees.
