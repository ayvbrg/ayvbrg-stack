# Plan and grill

![In a late-night workshop, Dexter questions Ayushman with a clipboard while Eggbot sketches the plan and Hermes carries a folder between the .plans/ drawers inbox, next, open and done.](./images/04-plan-and-grill.jpg)

Small tasks don't need a plan. Use one when the work spans more than one PR or more than a day, or has product decisions still open. In this page you capture an idea, settle its decisions in a grilling session, and give each PR a checklist when the work needs several.

## Plans are folders that move between states

The plan skills keep plans in a local `.plans/` folder. Each plan is one folder, `<state>/<slug-id>/`, and its state is the folder it is in:

```mermaid
stateDiagram-v2
    [*] --> drafts: plan-add
    drafts --> open: dispatch plan, when nothing is left to decide
    open --> done: plan-sync, when the delivery gate has evidence
    open --> discarded: plan-sync, with the reason
    drafts --> discarded
```

| State | Holds |
|---|---|
| `drafts/` | work nobody has started. Current position lists the open questions, or says the plan is ready to dispatch. |
| `open/` | claimed work, including blocked work and work waiting for a review or a rollout. |
| `done/` | work whose delivery gate has evidence. A merged PR proves the merge, not the rollout. |
| `discarded/` | work that stopped, with the reason. |

The slug-id is a few lowercase words in your own terms, such as `fix-duplicate-exports`. It stays the same as the folder moves. When the work comes from a ticket, prefix the ticket ID: `abc-123-fix-duplicate-exports`.

Over time a plan folder collects:

```text
open/fix-duplicate-exports/
|-- plan.md        Request, Current position, PRs, Journal, Delivery, Resolution
|-- spec.md        from the Multi-phase plan playbook: problem, solution, decisions, tests, delivery gate, exact verify commands
|-- tickets/       one file per phase: 01-<slug>.md, 02-<slug>.md, each with "Blocked by" and checkbox acceptance
|-- briefs/        one immutable brief per delegate
|-- decisions/     the decision trail as TSV
|-- notes/
`-- evidence/      recordings, logs, and the plan-sync snapshot
```

[`plan-spec`](../../skills/plan-spec/SKILL.md) defines this contract. Read it before you edit plan records by hand.

## 1. Capture the idea

```text
/plan-add let users resume an upload after the app restarts
```

[`plan-add`](../../skills/plan-add/SKILL.md) searches every state for a plan with the same intent first, and reuses one when it finds it. Otherwise it writes `drafts/<slug-id>/plan.md` with the request and a short snapshot of the related code and prior work.

## 2. Grill the open decisions

```text
let's start a /grill-with-docs session on resume-uploads. grill me only on product decisions.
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

## 3. Settle the technical shape

Product decisions come from you. Technical decisions come from evidence. After grilling, I ask for that evidence before any code:

```text
take the decisions and run /architect. answer the open technical questions with prototypes. show me the plan. don't implement until I say go.
```

- [`/architect`](../../skills/architect/SKILL.md) settles the interface, types, and module shape from the caller's side.
- [`/prototype`](../../skills/prototype/SKILL.md) builds a throwaway to answer a question an experiment can settle.
- [`/arena`](../../skills/arena/SKILL.md) gives the same design question to several models, has them judge each other's answers, and combines the best parts.

## 4. Give each PR a checklist

For one small PR, `plan.md` is the brief and you can dispatch it now. When the work needs several phases or PRs, call the [Multi-phase plan](../../skills/ayvbrg-mode/playbooks/multi-phase-plan.md) playbook once you are happy with the design:

```text
/ayvbrg-mode turn this design into a plan
```

In a new session, name the plan, as in `turn the resume-uploads design into a plan`.

It writes `spec.md`, one section per PR in `plan.md`, and one file per phase in `tickets/`. Each PR section has checkboxes for what the PR depends on, the files it edits, the one change it builds, the result you see, and its verification. A PR counts as verified only when its unit, live, and perf boxes are all checked. The agent then hands back the PR list and stops.

The plan stays in `drafts/` until you dispatch it.

## Prompts to copy

```text
/plan-add let teams share a credit pool. capture it as a draft, with the related code and prior plans.
```

```text
let's start a /grill-with-docs session on shared-credit-pool. look up every fact yourself. grill me only on product decisions.
```

```text
split shared-credit-pool into its separate decision areas first. give me one grilling thread per area.
```

```text
take the settled decisions and run /architect. answer the open technical questions with prototypes. show me the plan as a page. don't implement until I say go.
```

```text
/arena should the pool live in the billing service or the gateway? cross-judge the answers and combine the best parts.
```

```text
/ayvbrg-mode turn the shared-credit-pool design into a plan
```

Next: [Build with delegates](05-build.md).
