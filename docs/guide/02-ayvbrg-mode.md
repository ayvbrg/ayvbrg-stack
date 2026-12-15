# Route work through `/ayvbrg-mode`

![Ayushman pulls a switch lever under an /ayvbrg-mode departure board, routing his six agents on handcars toward gates labeled bug fix, feature and investigation.](./images/02-ayvbrg-mode.jpg)

You start every task that needs rigor with `/ayvbrg-mode`. In Codex, type `$ayvbrg-mode`. In this page you learn what happens to your prompt, and what a good prompt contains.

## What happens to your prompt

```mermaid
flowchart TD
    A[Your prompt] --> B[Restate the goal and the smallest change]
    B --> C{Workspace playbook in docs/agents/playbooks?}
    C -->|yes| D[Read the global playbook, then the workspace extension]
    C -->|no| E{Match a global playbook}
    E -->|read-only question| F[Investigation]
    E -->|defect| G[Bug fix]
    E -->|new behavior| H[Feature]
    E -->|structure only| I[Refactoring]
    E -->|measured slowness| J[Perf issue]
    E -->|PR status| K[Babysit]
    E -->|written plan| L[Full-stop or Full-send]
    E -->|no match or large| M[figure-it-out]
    D --> N[Copy the steps into the todo list]
    F --> N
    G --> N
    H --> N
    I --> N
    J --> N
    K --> N
    L --> N
    M --> N
    N --> O[Run each step, calling skills as the steps need them]
```

The agent's first message restates your goal and the smallest change that meets it. Read that message. A wrong restatement costs you one reply to correct. A wrong fix costs you a review round.

The agent copies the playbook's steps into its todo list before it explores code. A step it skips appears as `skip: <reason>`, so you can see what it left out.

There are 23 playbooks in [`skills/ayvbrg-mode/playbooks/`](../../skills/ayvbrg-mode/playbooks/). The ones I use most are Bug fix, Feature, Investigation, Babysit, and Full-stop.

## Workspace playbooks extend global ones

Some work repeats inside one workspace with steps that only make sense there, such as onboarding a new model provider, or a review loop with a particular team's bots. I write those steps as workspace playbooks under `docs/agents/playbooks/`, listed in `docs/agents/playbooks/TOC.md`.

`ayvbrg-mode` prefers a matching workspace playbook. A workspace playbook with a global playbook's name is an overlay: it extends the global one instead of replacing it, and its rules win on conflict. The agent reads the global Babysit playbook first, then the workspace `babysit.md`, and gives both paths to its workers. A workspace playbook with a new name, such as model onboarding, stands on its own.

To write one, ask for it:

```text
/automate-me turn what we just did into a workspace playbook for onboarding a new image model
```

## What goes in a prompt

A useful prompt carries up to five things, and each fits in a sentence:

- **The goal.** Say what is wrong, or what you want.
- **The done check.** It must be able to pass or fail.
- **The proof you want to see.** A recording of the flow, the stored value, or a before and after number.
- **What you already know.** A ticket link, a trace, or a log line saves a search.
- **The gates.** Each of "repro first", "don't implement until I say go", and "don't merge" changes what the agent does.

```text
/ayvbrg-mode read this ticket, the linked chat thread, and the trace. find the root cause. done means a failing test that reproduces it, then the fix, then a recording of the flow working. grill me only on product decisions.
```

"Grill me only on product decisions" is a sentence I use often. It tells the agent to settle technical questions itself, with prototypes and evidence, and to bring me only the choices that depend on what the product should do.

## How much the agent decides alone

The default is autonomy. [`worker.md`](../../skills/ayvbrg-mode/worker.md), which every subagent reads first, says: make any choice you can undo, then say what you chose and why. The agent stops only for these:

- a deploy,
- deleted data,
- a force-push to a shared branch,
- a message to someone outside the run.

Your own gates add to that list. "Don't merge any PRs yet" and "show me the plan before you implement" hold for the whole run.

I separate the two kinds of control on purpose. The agent owns how the work gets done. I own what gets built, and when it ships.

## Prompts to copy

```text
/ayvbrg-mode users get two notifications after a retry. repro first, then fix and verify. don't merge.
```

```text
/ayvbrg-mode add a resumable upload. done means an upload survives an app restart, shown in a recording. grill me only on product decisions.
```

```text
/ayvbrg-mode how does a turn get billed end to end? answer only, don't change code.
```

```text
/ayvbrg-mode the list page takes two seconds to load. measure first, find what limits it, and show the before and after numbers.
```

```text
/automate-me turn what we just did into a workspace playbook for adding a new image model.
```

Next: [Understand before you change](03-understand.md).
