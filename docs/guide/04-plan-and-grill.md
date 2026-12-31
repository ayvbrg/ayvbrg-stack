# Plan and grill

![In a late-night workshop, Dexter questions Ayushman with a clipboard while Eggbot sketches the plan and Hermes carries a folder between the .plans/ drawers inbox, next, open and done.](./images/04-plan-and-grill.jpg)

Small tasks don't need a plan. Use one when the work spans more than one PR or more than a day, or has product decisions still open. In this page you settle an idea's decisions in a grilling session, then write the plan.

## A plan is one spec, plus tickets when it needs them

```text
brain/plans/fix-duplicate-exports/
|-- spec.md        problem, solution, decisions, checks, PRs, what "done" means, and a dated log
`-- tickets/       one file per phase: 01-<slug>.md, 02-<slug>.md
```

The folder never moves. Its state is a property at the top of `spec.md`:

```mermaid
stateDiagram-v2
    [*] --> ready: ayvbrg-plan writes it
    ready --> open: dispatch plan
    open --> done: every "Done when" line has evidence
    ready --> dropped
    open --> dropped: with the reason
```

A merged PR proves the merge, not the rollout, so a plan with a production check stays `open` until someone has run that check. Each ticket has its own state, the PR that carries it, and links to its spec and to the tickets that block it. `brain/index.md` lists the plans that are `ready` or `open`.

Recordings, logs, and delegates' notes go in `artifacts/<slug>/`, which Git ignores.

## 1. Grill the open decisions

```text
let's start a /grill-with-docs session on letting users resume an upload after the app restarts. grill me only on product decisions.
```

[`grill-with-docs`](../../skills/grill-with-docs/SKILL.md) runs two skills together:

- [`grilling`](../../skills/grilling/SKILL.md) interviews you, one round at a time.
- [`domain-modeling`](../../skills/domain-modeling/SKILL.md) checks every term against `GLOSSARY.md`. It updates the glossary as terms settle, and offers an ADR for a decision that is hard to reverse, surprising without context, and the result of a real trade-off.

A round works like this:

```mermaid
sequenceDiagram
    participant A as Agent
    participant S as Subagents
    participant Y as You
    A->>A: Map the design as a tree of decisions
    A->>S: Look up every fact the frontier needs
    S-->>A: Facts, with sources
    A->>Y: One HTML page: each open decision, an exhibit, and a recommended answer
    Y-->>A: Respond, then paste the copied answers
    A->>A: Record settled decisions, glossary terms, and ADRs
    A->>Y: Next round, until no decision is left
```

Three rules make a round fast to answer:

- **Facts are the agent's job.** The agent looks up anything the code or the docs can answer. It asks you only for decisions.
- **Every question has a recommended answer.** You can accept the recommendation, pick another option, or add a note. A note outranks the option you picked.
- **Each decision has one exhibit.** It is a UI mock, a schema, a code snippet, or a state machine, so you can judge it without reading the code.

The round is one HTML page, packed into a single file. Open it, choose answers, press **Respond**, then **Copy response**, and paste the result back into the chat. A decision you didn't open stays unsettled.

The session ends when the agent sends a final page with no open questions and you confirm it.

For a large design, I split it into one session per decision area first, and grill each one in its own thread.

## 2. Settle the technical shape

Product decisions come from you. Technical decisions come from evidence. After grilling, I ask for that evidence before any code:

```text
take the decisions and run /architect. answer the open technical questions with prototypes. show me the plan. don't implement until I say go.
```

- [`/architect`](../../skills/architect/SKILL.md) settles the interface, types, and module shape from the caller's side.
- [`/prototype`](../../skills/prototype/SKILL.md) builds a throwaway to answer a question an experiment can settle.
- [`/arena`](../../skills/arena/SKILL.md) gives the same design question to several models, has them judge each other's answers, and combines the best parts.

## 3. Write the plan

Once you are happy with the design, write it up:

```text
/ayvbrg-plan
```

[`ayvbrg-plan`](../../skills/ayvbrg-plan/SKILL.md) works from the conversation, so run it in the session that settled the design. It updates a plan that already has the same intent. Otherwise it writes `spec.md`, and it adds one ticket per phase when the work needs several phases or PRs. Each PR has a live check beside its tests, because tests alone don't show that a user can do the thing. The agent then hands back the PR list and stops.

## Prompts to copy

```text
let's start a /grill-with-docs session on letting teams share a credit pool. look up every fact yourself. grill me only on product decisions.
```

```text
split the credit pool into its separate decision areas first. give me one grilling thread per area.
```

```text
take the settled decisions and run /architect. answer the open technical questions with prototypes. show me the plan as a page. don't implement until I say go.
```

```text
/arena should the pool live in the billing service or the gateway? cross-judge the answers and combine the best parts.
```

```text
/ayvbrg-plan write up the credit pool design as shared-credit-pool
```

Next: [Build with delegates](05-build.md).
