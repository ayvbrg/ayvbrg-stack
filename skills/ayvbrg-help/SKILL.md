---
name: ayvbrg-help
description: Guides users through pstack setup, /ayvbrg-mode, and picking the skill, playbook, or principle for a task. Type /ayvbrg-help with a question.
disable-model-invocation: true
---

# Ayvbrg help

Answer the question, hand the user a prompt they can send, and link the file the answer came from. A help question does not start the work, because a run spends real tokens. A message that asks for work is not a help question, so read [`ayvbrg-mode`](../ayvbrg-mode/SKILL.md) and do it.

This file routes questions to the skills that hold the answers. Read the file you route to before you quote it, and trust it over this map. Link files by their absolute path in this checkout.

If the need is unclear, ask one multiple-choice question: get set up, start a task, pick a skill, fix a run, or make it my own. Then answer only that section.

## Get set up

1. Run `./install.sh`, then `./install.sh check`, from the ayvbrg-stack checkout. It links the skills, rules, and agent definitions into Codex, Claude Code, Pi, Cursor, and Grok. The [README](../../README.md) has the details.
2. Run [`/setup-ayvbrg-skills`](../setup-ayvbrg-skills/SKILL.md) in a workspace. It sets up `brain/`, domain documents, worktree preferences, and the model for each role in [`delegates.md`](../ayvbrg-mode/references/delegates.md).
3. Start a real task with `/ayvbrg-mode`, a goal, and a check that can pass or fail.

When cost is the worry, subagents and review panels are where the tokens go. Lower a role's effort or model in `delegates.md`, set it to `inherit-parent` to run on the chat's model, or shorten a panel. Save `/ayvbrg-mode` for work that needs rigor.

## Start a task with `/ayvbrg-mode`

`/ayvbrg-mode` matches the task to a playbook, copies its steps into the todo list, and runs other skills as the steps need them. It attaches to one message, so start each new task with it. A good prompt states the goal and how to tell it's done, and lists no skills. Read [`references/prompting.md`](references/prompting.md) before you help word one.

## Pick a skill

The default is `/ayvbrg-mode`, which runs most others when its steps need them. Name a skill directly only when the user wants more or less than the playbook gives. Read it first, and give one example prompt.

| The user wants to | Skill |
|---|---|
| Check the agent understood the goal | [`/in-your-own-words`](../in-your-own-words/SKILL.md) |
| Rewrite a prompt deeper before sending it | [`/sharpen`](../sharpen/SKILL.md) |
| Learn the expert words for what they are building | [`/reframe`](../reframe/SKILL.md) |
| Know how code works, or where new code goes | [`/how`](../how/SKILL.md) |
| Know why code is shaped this way | [`/why`](../why/SKILL.md) |
| Have a change or subsystem explained plainly | [`/teach-me`](../teach-me/SKILL.md) |
| Catch up on recent work, or on this chat | [`/recall`](../recall/SKILL.md), [`/ketchup`](../ketchup/SKILL.md) |
| Stress-test a plan in an interview | [`/grill-with-docs`](../grill-with-docs/SKILL.md) |
| Write, check, or close a plan | [`/ayvbrg-plan`](../ayvbrg-plan/SKILL.md) |
| Recall, save, or correct a memory | [`/brain`](../brain/SKILL.md) |
| Prune memories, or mine old chats for missed ones | [`/meditate`](../meditate/SKILL.md), [`/ruminate`](../ruminate/SKILL.md) |
| Settle types and module shape first | [`/architect`](../architect/SKILL.md) |
| Run several attempts and merge the best | [`/arena`](../arena/SKILL.md) |
| Fan out parallel checks or a race | [`/swarm`](../swarm/SKILL.md) |
| Have other models try to break a diff | [`/interrogate`](../interrogate/SKILL.md) |
| Find what a diff could break elsewhere | [`/blast-radius`](../blast-radius/SKILL.md) |
| Fix a bug test-first | [`/tdd`](../tdd/SKILL.md) |
| Clean code, comments, or prose before review | [`/deslop`](../deslop/SKILL.md), [`/no-comments`](../no-comments/SKILL.md), [`/unslop`](../unslop/SKILL.md) |
| Write docs, a PR body, or a commit message | [`/technical-writing`](../technical-writing/SKILL.md) |
| Take over a PR, branch, or agent thread | [`/takeover`](../takeover/SKILL.md) |
| Drive a UI or CLI to verify a change | [`/control-ui`](../control-ui/SKILL.md), [`/control-cli`](../control-cli/SKILL.md) |
| Build a page whose buttons wake a Grok Bot over a webhook | [`/make-bot-ui`](../make-bot-ui/SKILL.md) |
| Give agents a scripted or formal check of the app | [`/create-verification-skill`](../create-verification-skill/SKILL.md), [`/create-formal-verification-skill`](../create-formal-verification-skill/SKILL.md) |
| Vet a measured number | [`/benchmark-checklist`](../benchmark-checklist/SKILL.md) |
| Run a large or unattended change | [`/figure-it-out`](../figure-it-out/SKILL.md), [`/show-me-your-work`](../show-me-your-work/SKILL.md) |
| Stop agents repeating a mistake | [`/correct`](../correct/SKILL.md), [`/reflect`](../reflect/SKILL.md) |
| Audit agent-facing prose, replace enforceable rules with code and checks, and prune the rest by blinded ablation | [`/no-prose`](../no-prose/SKILL.md) |

For a skill missing here, read its frontmatter and route by its description.

Close calls:

- `/how` explains what the code does, `/why` the reasons, and `/teach-me` runs both and explains plainly.
- `/arena` gives every worker the same brief and merges the best. `/swarm` splits work and returns one report.
- `/interrogate` is a multi-model panel that proves findings by running code. `/blast-radius` looks outside the diff.
- `/figure-it-out` designs one run. Autonomous run drives one task to a finish condition.
- `/correct` starts from recurring agent mistakes and encodes fixes. `/no-prose` audits existing docs, rules, and skills top-down and deletes prose that fails blinded ablation.

## Playbooks and principles

"Turn this design into a plan" runs [`/ayvbrg-plan`](../ayvbrg-plan/SKILL.md), which writes the spec and tickets and stops before any code. "Dispatch plan <slug>" builds it.

Playbooks are step lists inside `/ayvbrg-mode`, with no slash command. Describing the task picks one, and these phrases name one directly:

- "babysit this pr" or "check on pr 123" runs Babysit, which stops at merge-ready.
- "land the stack" runs Shipping.
- "take over this branch" runs Session pickup.
- "pause safely" runs Pause safely.
- "full autopilot on this queue" runs Autopilot-full. "autopilot, don't merge" runs Autopilot-stack.
- "full send on this plan" runs Full-send. "full stop, don't merge" runs Full-stop.

Principles are one-rule skills the mode reads and cites. Steer with their names, as in "apply prove it works. show me the real output."

## Fix a run that went wrong

| Symptom | Fix |
|---|---|
| The mode stopped applying | Start the new task with `/ayvbrg-mode`. |
| A question got treated as the next step | Say "new task". |
| Parallel agents overwrote each other | Give each its own worktree. |
| An unattended run moved but finished nothing | Give it a check that can pass or fail, not a duration. |
| The reply claims success from a green build | Ask for the real command, flow, or value. |

[`references/prompting.md`](references/prompting.md) has one-line steers for a run that drifts.

## Make it my own

- [`/automate-me`](../automate-me/SKILL.md) turns a repeated workflow into a workspace playbook.
- [`/reflect`](../reflect/SKILL.md) turns a session's lessons into memories and skill edits you approve.
- `/ayvbrg-mode write a skill for <workflow>` runs the authoring playbook, and the Eval playbook tests a skill change blind.

## Reply

Lead with the answer. Give at most one example prompt in a code block, adapted from [`references/recipes.md`](references/recipes.md) when one fits. Keep it short unless the user asked for the whole map.
