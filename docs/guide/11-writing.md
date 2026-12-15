# Pick a writing skill

![Ayushman writes at his desk while Dexter crosses out words in red and Hermes holds an unslop sign.](./images/11-writing.jpg)

Five skills cover writing. `unslop` is the core: a numbered list of AI tells that the other four apply as their last pass. Load the skill that matches what you are writing, and it brings `unslop` with it.

| You are writing | Load | It adds |
| --- | --- | --- |
| A README, docstring, API doc, RFC, commit message, or PR description | [`technical-writing`](../../skills/technical-writing/SKILL.md) | Diátaxis structure and sentence rules for instructions. It tells the agent to apply `write-docs` too. |
| Reference prose that needs its tells checked | [`write-docs`](../../skills/write-docs/SKILL.md) | Answer.AI's list of reference-prose tells, banned words, and rules per doc type. |
| A message to a person, a post, an announcement, or a tutorial | [`write-prose`](../../skills/write-prose/SKILL.md) | The narrative tells, banned words, and voice rules for messages. |
| A summary of a conversation, meeting, PR, paper, or diff | [`write-summary`](../../skills/write-summary/SKILL.md) | What a summary must keep: who holds each position, the status of each thread, and the reasons. Pair it with `write-docs` or `write-prose` for the sentences. |
| Any text, alone or as the last pass of the skills above | [`unslop`](../../skills/unslop/SKILL.md) | The core list of AI tells: dashes, filler, hedging, AI vocabulary, forced threes, and passive voice. |

Every writing skill ends with `unslop`, and `unslop` links to nothing, so the chain never loops. `technical-writing` also pulls in `write-docs`. The `write-*` skills come from Answer.AI's [aai-pyskills](https://github.com/AnswerDotAI/aai-pyskills) and keep their own lists of tells, so some rules appear in both places.

## Examples

```text
/technical-writing write the README for hooks/
/write-prose draft the Slack reply to the reviewer
/write-summary summarize this thread for the PR description
/unslop tighten this paragraph
```

## Code and comments

Two other skills clean code rather than prose. [`deslop`](../../skills/deslop/SKILL.md) removes AI-written code patterns from a branch's diff before review. [`no-comments`](../../skills/no-comments/SKILL.md) runs Comment Sicko, which deletes comments that restate the code.

## Check a draft

`slop-check` scores a Markdown file with [slopometer](https://github.com/AnswerDotAI/slopometer) and lists its worst findings:

```bash
slop-check README.md
```

It exits 1 when the worst finding reaches 12 or the density reaches 20. The `stop` hook runs the same scoring on every final reply of 40 or more words.

Next: [Hooks](12-hooks.md).
