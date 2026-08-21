# Model routing

Which model a delegate gets, by the shape of the work rather than by its size.
`ayvbrg-mode` points here from its Subagents section. Read it before spawning a
delegate; skip it when you are doing the work yourself.

## The four roles

- **judgment.** Cross-cutting design, gnarly concurrency, subtle algorithms, and any
  brief whose intent is vague enough that the delegate has to decide something. Your
  strongest reasoning model.
- **precision.** A fully specified sequence to execute to the letter, where the brief
  already made every decision. Your strongest instruction-follower.
- **bulk.** Trivial mechanical edits, sweeps, renames, and the reading you route out to
  protect the main thread. Your fast model.
- **prose.** Writing and reviewing anything a human reads, and judgment calls about
  wording.

Difficulty picks the role, not token count. A one-line change to a lock ordering is
**judgment**. A thousand-line rename is **bulk**.

A second opinion is the same brief against a different model. Agreement across two is
high signal, so a review panel spends **judgment** and **prose** rather than two runs of
one model.

## The map

Set per runtime, because each names its models differently. These are starting choices
rather than benchmarked ones. Change any line; a role with no line runs on the parent
chat model.

| Role      | Claude Code | Codex              | Cursor                         | OpenCode              |
| --------- | ----------- | ------------------ | ------------------------------ | --------------------- |
| judgment  | `fable`     | `gpt-5.6-sol-high` | `gpt-5.6-sol-xhigh`            | `openai/gpt-5.6-sol`  |
| precision | `opus`      | `gpt-5.6-sol-high` | `cursor-grok-4.6-high-fast`    | `openai/gpt-5.6-sol`  |
| bulk      | `opus`      | `gpt-5.6-sol-high` | `cursor-grok-4.6-high-fast`    | `openai/gpt-5.6-sol`  |
| prose     | `fable`     | `gpt-5.6-sol-high` | `claude-fable-5-thinking-high` | `openai/gpt-5.6-sol`  |

Treat a model name from the user as intent, not as a trusted runtime id. Before
launching, resolve it against that runtime's catalog or supported aliases. Use an
exact available id when one exists; otherwise choose the valid id or alias for the
same model family. Never invent an id. Report the resolved value when it differs
from what the user supplied.

Every id above was read from the runtime's own catalog on 2026-08-21. Claude Code's
column uses the aliases its agent tool accepts rather than full ids.

OpenCode mirrors Codex because its OpenAI provider is the one this machine drives.
`openai/gpt-5.6-sol` is the same model Codex runs, reached through OpenCode's provider
prefix. When a second provider comes into use there, split the column by role again
rather than leaving one model doing all four jobs.

## Refreshing this table

Catalogs churn. Three of the four runtimes will list theirs:

```bash
codex debug models
cursor-agent --list-models
opencode2 models
```

Claude Code has no list command. `claude --model <name>` takes either an alias or a full
id, and the agent tool accepts `opus`, `sonnet`, `haiku`, and `fable`. Resolve a
family name to one of those aliases. If a full id is rejected before the task starts,
retry once with the matching alias and report the correction.

Run `/setup-ayvbrg-models` to rewrite the table from what those commands report.

## Related

- The Subagents section of `~/.agents/AGENTS.md` owns what goes in a delegate's
  brief. This file owns only which model receives it.
- `ayvbrg-mode`'s Subagents section owns worktree isolation and who reviews the diff.
