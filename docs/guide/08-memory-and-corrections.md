# Remember and correct

![Eggbot builds a guard rail at a cliff edge while Ayushman writes in a MEMORY.md notebook and Samwise labels the rail hook.](./images/08-memory-and-corrections.jpg)

An agent that makes the same mistake twice costs you two corrections. In this page you turn each correction into something the next session can't skip.

## Fix it at the highest level that works

```mermaid
flowchart TD
    A[You correct an agent] --> B{Has the mistake happened before?}
    B -->|no| C[Save it to the brain]
    B -->|yes| D[Run /correct]
    D --> E{Highest level that prevents it}
    E --> F[Architecture: the mistake can't be written]
    E --> G[Types, lint, or CI fail on it]
    E --> H[A test catches it]
    E --> I[A doc rule, paired with its enforcer]
    I -.happens again.-> E
```

[`/correct`](../../skills/correct/SKILL.md) searches your session history for classes of mistakes. It fixes each class at the highest level that works: architecture first, then types, lint, and CI, then tests, and docs last. It keeps a table that pairs each rule with what enforces it. When a rule enforced only by a doc is broken again, move it up one level. Delete a rule once its mistake can no longer happen.

After a long task, I run [`/reflect`](../../skills/reflect/SKILL.md). It turns what the session learned into memories and edits to the skills that ran.

## Hook rules

When a shell command, tool call, file path, or end-of-turn check can catch the mistake, the enforcer is a hook rule. Add it to the project's `.agents/hooks/rules.toml`, or to [`hooks/rules.toml`](../../hooks/rules.toml) for every project. A `block` rule stops the call and names the right command. A `note` rule lets the call through with a reminder. [Hooks](12-hooks.md) walks through adding and testing a rule.

A question I ask after a bad run is "what in my prompt would have prevented this?" The answer often becomes a sentence in a playbook.

## The brain

The brain holds facts and preferences that every future session should know, but that no doc owns. It is a folder of Markdown notes in the project:

```text
brain/
|-- index.md                    generated: one line per note, with when to load it
|-- memories/<area>/<topic>.md  one topic per note
`-- plans/<slug>/spec.md
```

The [`brain`](../../skills/brain/SKILL.md) skill reads and writes it. These rules keep it useful:

- A `context` hook adds `index.md` to every session when it starts, resumes, or compacts.
- Each note's `description` says when to load it, such as "Load before starting a local stack". The agent opens a note only when its description matches the task.
- A script builds `index.md` from those descriptions. Agents never edit the index, so a memory can't end up in it.
- Each entry is one line and ends with its source and date: `[source: <thread or PR link>; added: YYYY-MM-DD]`.
- Procedures go in docs, plan details go in the plan's log, and secrets go nowhere.
- The agent names the entries that shaped a decision, which points you to the stale one when a decision looks wrong.

Agents save a correction when you make it. To be explicit, end the correction with "save that to the brain".

## Prune the brain

Two skills run only when you ask. Each one proposes changes and waits for your approval:

- [`/meditate`](../../skills/meditate/SKILL.md) checks every entry against the code and proposes what to fix, merge, delete, or turn into a check.
- [`/ruminate`](../../skills/ruminate/SKILL.md) reads what you typed in past sessions and proposes corrections the brain missed.

## Prompts to copy

```text
that's the second time you used a host-managed worktree. save that to the brain, and add a correction rule with what enforces it.
```

```text
/correct
```

```text
/ruminate the last two weeks. what did I correct more than once?
```

```text
/reflect that took too long. capture what we learned as an edit to the skill that ran.
```

```text
what in my prompt would have prevented this? suggest the sentence to add to the playbook.
```

```text
/brain what do we know about running the gateway locally?
```

Next: [How ayvbrg-stack differs from pstack](09-vs-pstack.md).
