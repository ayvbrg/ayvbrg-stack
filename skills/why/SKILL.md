---
name: why
description: "Use when the user asks why code was designed that way, wants the history behind a decision, or a workflow needs rationale, past failures, or preservation constraints from the shared record. Use the full source panel only for an explicit exhaustive investigation or full audit."
disable-model-invocation: true
---

# Why

Investigate the reasons behind the code's design. Use [How](../how/SKILL.md) for runtime behavior.

## Evidence standard

Code shows what exists, not why it exists. Ground claims in commits, pull requests, tickets, documents, chat, observability, error tracking, or analytics. Label uncited intent as inference. Preserve contradictions and gaps.

Before synthesis, read [Epistemics](references/epistemics.md). Use its confidence tiers and phrasing in the output.

## Step 1. Anchor the question

State the target and the question. Resolve vague targets from the current conversation and say what you chose.

Build a compact code anchor:

- relevant paths, line ranges, and symbols
- blame and history for the target
- substantive pull requests and linked tickets
- dates, authors, and identifiers that help search other systems

Pass this code anchor to the investigators so they can reuse it.

## Step 2. Pick investigation depth

### Default

Dispatch one read-only investigator using the Heavy reasoning role in [Delegate roles](../ayvbrg-mode/references/delegates.md).

Give it:

1. the [investigator prompt](references/investigator-prompt.md) in `default` mode, with its assigned source set and access scope
2. the code anchor
3. the user's question
4. the [source playbook index](references/source-playbook.md) and its matching category playbooks
5. the [incident and postmortem playbook](references/sources/incident-postmortem.md) when the target looks defensive

Assign source control and the available evidence sources most likely to answer the question, within the existing access grant. The investigator may follow relevant links across that assigned set. It reports what it searched, null results, and sources it could not access. An unsearched source is a gap, not a null result.

### Full source panel

Use the full panel only when the user explicitly asks for exhaustive coverage, every source, or a full audit.

Map available tools to these categories:

1. source control history
2. issue or ticket tracking
3. long-form documents
4. real-time team chat
5. infrastructure observability
6. error or exception tracking
7. product analytics

Start one Heavy reasoning investigator per available category in one batch. Each receives the shared investigator prompt in `full-panel` mode, its assigned category and access scope, its category playbook, the code anchor, and the question. Each searches its own category and returns cross-category leads to the parent. Record unavailable categories as gaps. Null results from searched categories are evidence.

## Step 3. Synthesize

For the default path, synthesize the investigator's findings directly. For a full panel, dispatch one read-only Heavy reasoning synthesizer with:

1. every finding and null result
2. the code anchor
3. the question
4. [Epistemics](references/epistemics.md)
5. the [synthesizer prompt](references/synthesizer-prompt.md)

Spot-check citations before presenting the result. Keep direct evidence, inference, competing hypotheses, and unknowns separate.

## Output

Adapt these sections to the evidence:

- **Question.** The target and what the user asked.
- **Code.** Paths, symbols, and history anchors.
- **Direct evidence.** Cited claims.
- **Reasonable inference.** Each claim includes its inference chain and confidence.
- **Competing hypotheses.** Include only when the record supports more than one account.
- **Unknowns.** Missing answers and inaccessible sources.
- **Sources consulted.** One line per searched or unavailable source, including null results.

If the user plans to change the code, end with Preserve, Change, Avoid, and Risk constraints derived from the evidence.
