---
disable-model-invocation: true
name: ayvbrg-help
description: "Help with this agent catalog: setup, starting ayvbrg-mode, which skill, playbook, or principle fits a task, and repairing a run that went wrong. Use for /ayvbrg-help or a how-do-I question about these skills. A request to do work goes to ayvbrg-mode."
---

# Ayvbrg help

Answer a question about this catalog from the file that owns the answer. This file is the map. The owners hold the details.

## Steps

1. **Classify the message.** A help question asks how to set up, start, choose, or repair. A work request asks for a result, as in "use ayvbrg-mode to fix this bug". Run a work request under [ayvbrg-mode](../ayvbrg-mode/SKILL.md) and leave this skill. Done when the message is one or the other.
2. **Route.** Pick one branch from the map. When two branches still fit after you read the conversation, ask one multiple-choice question that lists the branch names, then answer the chosen branch.
3. **Read the owner.** Read the owner file for that branch, and check the state below. The owner wins when it disagrees with this map. Done when every claim in your answer traces to a line you read this session.
4. **Reply.** Lead with the answer. Give one example prompt in a code block, written for the user's harness: `$name` in Codex, `/name` in Claude Code. Link the owner file. End the turn there. The user sends the prompt, because a run spends tokens they did not ask to spend. Give the whole map only when asked for it.

## Map

| Branch | Owner |
| --- | --- |
| Get set up | [README](../../README.md) sections "Install and verify", "Configure a workspace", and "Configure models". [REFERENCE](../../REFERENCE.md#installation-and-updates) for what the link script installs. |
| Start a task | [README](../../README.md#start-a-task) for prompt examples. A good prompt states the goal and a check that can pass or fail. It names no skill sequence, because the mode selects one. |
| Pick a skill | [Choosing a skill](references/choosing-a-skill.md) |
| Pick a playbook | The Playbooks section of [ayvbrg-mode](../ayvbrg-mode/SKILL.md). A playbook is a step list inside the mode and has no command of its own. The user describes the task inside the mode, or names the playbook. |
| Steer with a principle | The Principles section of [ayvbrg-mode](../ayvbrg-mode/SKILL.md). The user steers by name, as in "apply prove it works, show me the real output". |
| Repair a run that went wrong | [Pitfalls](references/pitfalls.md) |
| Change the catalog | [automate-me](../automate-me/SKILL.md) captures a workflow as a workspace playbook. [reflect](../reflect/SKILL.md) turns a session's lessons into skill edits. [correct](../correct/SKILL.md) turns a repeated mistake into an enforced check. The [authoring playbook](../ayvbrg-mode/playbooks/authoring-a-skill.md) writes or edits a skill, and the [eval playbook](../ayvbrg-mode/playbooks/eval.md) tests the change. |

## State that changes the answer

Check these, and mention one only when it changes the answer:

- `readlink ~/.agents/skills` names the checkout that supplies the installed skills. A skill that exists only in another checkout or worktree is not installed.
- A workspace without `docs/agents/` has not run [setup-ayvbrg-skills](../setup-ayvbrg-skills/SKILL.md), so plan, domain-doc, and worktree preferences are unset.
- A workspace without a `verify-<app>` skill under `.agents/skills/` gives agents no scripted way to drive the app. Mention [create-verification-skill](../create-verification-skill/SKILL.md) when the question is about proving a change works.
