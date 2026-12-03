# Pick a writing skill

Five skills cover writing, and each fits a different kind of text. Load the one that matches what you are writing, then run `unslop` last.

| You are writing | Load | It adds |
| --- | --- | --- |
| A README, docstring, API doc, RFC, commit message, or PR description | [`technical-writing`](../../skills/technical-writing/SKILL.md) | Diátaxis structure and sentence rules for instructions. It tells the agent to apply `write-docs` too. |
| Reference prose that needs its tells checked | [`write-docs`](../../skills/write-docs/SKILL.md) | Answer.AI's list of reference-prose tells, banned words, and rules per doc type. |
| A message to a person, a post, an announcement, or a tutorial | [`write-prose`](../../skills/write-prose/SKILL.md) | The narrative tells, banned words, and voice rules for messages. |
| A summary of a conversation, meeting, PR, paper, or diff | [`write-summary`](../../skills/write-summary/SKILL.md) | What a summary must keep: who holds each position, the status of each thread, and the reasons. Pair it with `write-docs` or `write-prose` for the sentences. |
| Any of the above, as a last pass | [`unslop`](../../skills/unslop/SKILL.md) | The AI tells the other skills do not name, such as "serves as", vague attributions, and curly quotes. |

The links run one way. `technical-writing` pulls in `write-docs` and `unslop`, and `unslop` points to `write-docs` and `write-prose`. The `write-*` skills are exact copies of Answer.AI's [aai-pyskills](https://github.com/AnswerDotAI/aai-pyskills) and link only to each other.

## Examples

```text
/technical-writing write the README for hooks/
/write-prose /unslop draft the Slack reply to the reviewer
/write-summary /unslop summarize this thread for the PR description
```

## Code and comments

Two other skills clean code rather than prose. [`deslop`](../../skills/deslop/SKILL.md) removes AI-written code patterns from a branch's diff before review. [`no-comments`](../../skills/no-comments/SKILL.md) runs Comment Sicko, which deletes comments that restate the code.

## Check a draft

`slop-check` scores a Markdown file with [slopometer](https://github.com/AnswerDotAI/slopometer) and lists its worst findings:

```bash
slop-check README.md
```

It exits 1 when the worst finding reaches 12 or the density reaches 20. The `stop` hook runs the same scoring on every final reply of 40 or more words.

Back to [the guide index](README.md).
