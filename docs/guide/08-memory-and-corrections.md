# Remember and correct

![Eggbot builds a guard rail at a cliff edge while Ayushman writes in a MEMORY.md notebook and Samwise labels the rail hook.](./images/08-memory-and-corrections.jpg)

An agent that makes the same mistake twice costs you two corrections. In this page you turn each correction into something the next session can't skip.

## Fix it at the highest level that works

```mermaid
flowchart TD
    A[You correct an agent] --> B{Has the mistake happened before?}
    B -->|no| C[Save a memory entry]
    B -->|yes| D[Run /correct]
    D --> E{Highest level that prevents it}
    E --> F[Architecture: the mistake can't be written]
    E --> G[Types, lint, or CI fail on it]
    E --> H[A test catches it]
    E --> I[A doc rule, paired with its enforcer]
    I -.happens again.-> E
```

[`/correct`](../../skills/correct/SKILL.md) searches your session history for classes of mistakes. It fixes each class at the highest level that works: architecture first, then types, lint, and CI, then tests, and docs last. It keeps a table that pairs each rule with what enforces it. When a rule enforced only by a doc is broken again, move it up one level. Delete a rule once its mistake can no longer happen.

After a plan merges, I run two more:

- [`/plan-retro`](../../skills/plan-retro/SKILL.md) reviews finished and discarded plans for repeated misunderstandings, waits, and checks worth encoding.
- [`/reflect`](../../skills/reflect/SKILL.md) captures what a long task learned as an edit to the skill that ran it.

## Hook rules

When a shell command, tool call, file path, or end-of-turn check can catch the mistake, the enforcer is a hook rule. Add it to the project's `.agents/hooks/rules.toml`, or to [`hooks/rules.toml`](../../hooks/rules.toml) for every project. A `block` rule stops the call and names the right command. A `note` rule lets the call through with a reminder. [Hooks](12-hooks.md) walks through adding and testing a rule.

A question I ask after a bad run is "what in my prompt would have prevented this?" The answer often becomes a sentence in a playbook.

## Workspace memory

Memory holds facts and preferences that every future session should know, but that no doc owns. I keep it in the home repo as plain Markdown:

```text
memory/
|-- MEMORY.md          a few lines every session needs, then an index of topics
|-- preferences.md     one file per topic
|-- delegation.md
`-- ...
```

The rules that keep memory useful:

- A `context` rule with `when = "session-start"` adds `MEMORY.md` to every session when it starts, resumes, or compacts.
- Each index line says when to load the topic, such as "Load when starting a local stack". The agent opens a topic file only when its condition matches.
- Each entry is one line and ends with its source and date: `[source: <thread or PR link>; added: YYYY-MM-DD]`.
- Memory is data, not instructions. Plans go in the tracker and procedures go in docs. Memory never holds secrets.
- The agent says which memory entries shaped a decision, so you can find a stale entry when a decision looks wrong.

When I correct an agent, I usually end with "update your workspace memory".

## Clean up memory every night

A scheduled task, which I call Dreaming, runs once a night:

1. It reads the sessions, plans, and evidence since its last run.
2. It reviews every PR that merged in that window, with the plan-retro lenses.
3. It turns a correction that appeared twice into a correction rule, ranked by the same ladder as `/correct`.
4. It tidies the topic files and syncs the agent docs.
5. It commits once, as `Dream <date>: <summary>`.

It applies fixes only inside the home repo, and reports anything outside it as a follow-up.

## Prompts to copy

```text
that's the second time you used a host-managed worktree. update your workspace memory, and add a correction rule with what enforces it.
```

```text
/correct
```

```text
/plan-retro the plans that closed this week. what repeated, and what should become a check?
```

```text
/reflect that took too long. capture what we learned as an edit to the skill that ran.
```

```text
what in my prompt would have prevented this? suggest the sentence to add to the playbook.
```

```text
/recall what do we know about running the gateway locally?
```

Next: [How ayvbrg-stack differs from pstack](09-vs-pstack.md).
