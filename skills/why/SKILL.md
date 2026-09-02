---
name: why
description: "Trace design rationale across history and connected evidence, with citations, confidence, and gaps."
disable-model-invocation: true
---

# Why

Investigate the forces that shaped code. Use `how` for runtime behavior.

## Evidence standard

Code shows what exists, not why it exists. Ground claims in commits, pull requests, tickets, documents, chat, observability, error tracking, or analytics. Label uncited intent as inference. Preserve contradictions and gaps.

Read `references/epistemics.md` before synthesis. Its confidence tiers and phrasing are the output contract.

## Step 1. Anchor the question

State the target and the question. Resolve vague targets from the current conversation and say what you chose.

Build a compact code anchor:

- relevant paths, line ranges, and symbols
- blame and history for the target
- substantive pull requests and linked tickets
- dates, authors, and identifiers that help search other systems

Pass this anchor forward. Investigators should not rediscover it.

## Step 2. Pick investigation depth

### Default

Dispatch one read-only investigator using the Heavy reasoning role in `../ayvbrg-mode/references/delegates.md`.

Give it:

1. `references/investigator-prompt.md`
2. the code anchor
3. the user's question
4. `references/source-playbook.md` and the matching files under `references/sources/`
5. `references/sources/incident-postmortem.md` when the target looks defensive

The investigator searches source control and the available evidence sources most likely to answer the question. It reports what it searched, null results, and sources it could not access. An unsearched source is a gap, not a null result.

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

Start one Heavy reasoning investigator per available category in one batch. Each receives the shared investigator prompt, its category playbook, the code anchor, and the question. Record unavailable categories as gaps. Null results from searched categories are evidence.

## Step 3. Synthesize

For the default path, synthesize the investigator's findings directly. For a full panel, dispatch one read-only Heavy reasoning synthesizer with:

1. every finding and null result
2. the code anchor
3. the question
4. `references/epistemics.md`
5. `references/synthesizer-prompt.md`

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

## References

- `references/epistemics.md` defines confidence and phrasing.
- `references/investigator-prompt.md` is the investigator brief.
- `references/source-playbook.md` indexes the category playbooks.
- `references/sources/*.md` contains one playbook per evidence category.
- `references/synthesizer-prompt.md` is the full-panel synthesis brief.
