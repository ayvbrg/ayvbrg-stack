# Understand before you change

![In an archive library, Dexter studies code through a magnifying glass while Hermes brings old notes, under doors labeled /how and /why.](./images/03-understand.jpg)

About a quarter of my messages to agents are short: "status?", "continue", `/bro`, `/ketchup`. The rest of this page is the set of skills I use when I need to understand something, before I decide or edit anything.

## Ask how and why

| Skill | Use it when |
|---|---|
| [`/how`](../../skills/how/SKILL.md) | you want a traced walkthrough of how a subsystem works, with file and line references. |
| [`/why`](../../skills/why/SKILL.md) | you want the reason a thing was built this way. It reads the commits and PR discussions that introduced it and marks its own guesses. |
| [`/teach-me`](../../skills/teach-me/SKILL.md) | you want to understand a change or subsystem well enough to explain it. It runs how and why, then builds one explanation diagram by diagram. |
| [`/socratic-tutor`](../../skills/socratic-tutor/SKILL.md) | you want to be quizzed on a topic until you can do it unaided. It asks one question at a time, tracks a level per subskill, and saves state to resume later. |
| [`/recall`](../../skills/recall/SKILL.md) | you are resuming work and want your recent context on a topic rebuilt from your own session history. |

```text
/how does a retry reach the billing ledger? is there a path that debits twice?
```

```text
/recall the sandbox work from last week. what is left open?
```

## Ask for plain words

Agents write dense replies. When I can't follow one, I don't reread it. I ask again in a different shape:

| Skill | What you get |
|---|---|
| [`/bro`](../../skills/bro/SKILL.md) | the last reply restated in plain words, with no jargon. |
| [`/ketchup`](../../skills/ketchup/SKILL.md) | what changed in this session since your last message, with every item waiting on you listed so you can decide from the reply alone. |
| [`/ketchup-video`](../../skills/ketchup-video/SKILL.md) | the same catch-up as a short video of slides. |
| [`/show-me`](../../skills/show-me/SKILL.md) | a diagram, a call tree, or a shaped diff in place of prose. |

I understand stateful systems best through state diagrams. When an agent explains a retry or a lifecycle in prose, I ask for the state machine.

## Check the agent understood you

| Skill | What it does |
|---|---|
| [`/in-your-own-words`](../../skills/in-your-own-words/SKILL.md) | plays back your goal and the problem before any work starts. |
| [`/sharpen`](../../skills/sharpen/SKILL.md) | rewrites your prompt to be deeper, not bigger. It doesn't do the task. |
| [`/reframe`](../../skills/reframe/SKILL.md) | gives you the expert terms for something you can't name yet, then rewrites your description with them. |

For a long, noisy report, make the restatement the first step:

```text
/ayvbrg-mode read this thread. restate the underlying issue in plain words. don't change any code yet.
```

## Prompts to copy

```text
/why is this retry capped at three attempts? check the commits and PRs that set it.
```

```text
/teach-me the change in this PR. build it up diagram by diagram.
```

```text
/bro
```

```text
/ketchup what is waiting on me?
```

```text
/show-me the upload lifecycle as a state diagram, with the failure states marked.
```

```text
/in-your-own-words what do you think I want here, and what problem are we solving?
```

```text
/sharpen write a migration guide for the v2 config format.
```

Next: [Plan and grill](04-plan-and-grill.md).
