---
name: write-docs
description: "How to write reference prose. Read this before writing docstrings, READMEs, API docs, PR descriptions, or commit messages. Use write-prose for messages to users or colleagues."
---

# Write docs

Copied word for word from the module docstring of Answer.AI's [`write_docs.py`](https://github.com/AnswerDotAI/aai-pyskills/blob/e8ccf1413cba075bf03cf89bfb4f3e0d3c5ddc7e/aai_pyskills/write_docs.py) at that commit, with the shared tells from [`_writing.py`](https://github.com/AnswerDotAI/aai-pyskills/blob/e8ccf1413cba075bf03cf89bfb4f3e0d3c5ddc7e/aai_pyskills/_writing.py) filled in, under the [Apache 2.0 license](../../ANSWERAI-LICENSE). The only edit links the names of the sibling writing skills to their local copies.

<!-- Begin verbatim copy of write_docs.py's module docstring. -->

How to write reference prose. Read this before writing docstrings, READMEs, API docs, PR descriptions, or commit messages. Use [write-prose](../write-prose/SKILL.md) for messages to users or colleagues.

Every edit MUST improve prose for readers. Tells=symptoms, not lint rules: NEVER patch mechanically; rebuild from reader needs (see Rewriting).

# Writing Reference Prose

Scope: docstrings, comments, READMEs, API/reference docs, changelogs, PRs, commits (GOV.UK/GDS + ASD-STE100; plain, direct, author's voice, lead with what code does). Narrative/messages: [`write-prose`](../write-prose/SKILL.md); summaries: [`write-summary`](../write-summary/SKILL.md).

Good:

> `GatewayKernel` ties the three lower layers together. The ready-wait runs once per kernel, in `start`.[1][3] `watch` polls the process and the heartbeat. A process that dies unexpectedly broadcasts the synthesized `dead` status.[1] After three missed heartbeats,[4] the gateway marks the kernel `unresponsive` in its model. It clears the mark when the next echo arrives.
>
> The gateway never kills an unresponsive kernel.[2] A kernel becomes `dead` only when its process exits.[2] `restart` terminates and respawns with fresh ports in a new process. Clients see `restarting`, then `starting` once the new kernel is ready.[5]

Bad:

> This section describes how `GatewayKernel` manages the kernel lifecycle.[12] `GatewayKernel` ties the three lower layers together. Its `start` is the only place the ready-wait runs: once per kernel, ever.[1][3] The core mechanism: `watch`.[13] It isn't just a poller - it's the liveness authority.[14] Furthermore,[7] it polls the process and the heartbeat. A process that dies unexpectedly broadcasts the synthesized `dead` status, which every client receives.[1] Three missed beats[4] mark the kernel `unresponsive` in its model. The distinction is worth being precise about.[13] That marking is observational only - only process exit means dead -[2] and it clears itself on the next echo. So what does `restart` actually do?[15] It terminates and respawns; the kernel gains fresh ports, fresh channels, and a fresh interpreter via the new process,[16][17] so the channel set is rebuilt[1] and clients simply[3] see `restarting` then a fresh welcome-backed ready kernel.[5]

`[n]` marks tells; in both passages, 2nd=problem, 1st=fix. Unshown: 6, 8-11, 18, 19.

1. Tacked-on clauses & consequence glue: em dash (` - `,` -- `), `;`, `:`, `, and`, `, which`, or trailing `, so` / same-sense `, and` ("cache is warm, and calls are fast") restating/implying prior clause (list/example `:` OK; label+list=restatement). Rebuild from reader needs, never split or swap `, because`. Wrong register.
2. Key rule in aside: hidden in aside/contrast/parenthetical ("observational only" vs "never kills"). Own sentence/rule; state what system never does.
3. Emphasis devices: "ever/simply/just/the only place", bold/italics. Position key fact/sentence first; cut intensifiers.
4. Elegant variation: "heartbeat"->"beats". One name/concept, one meaning/term (ASD-STE100).
5. Flourish over identifier: "welcome-backed ready kernel" vs `starting`. Use real identifiers/states/values.
6. Hedging: "may/might/potentially/in some cases/should generally". State truth or direct uncertainty ("undefined with concurrent writers").
7. Filler: noting ("note that", "worth/important to note", "notably/importantly/interestingly", "keep in mind"->delete); transitions ("Furthermore/Moreover/Additionally/In conclusion/To summarize/When it comes to/In the realm of"->use "and"/"also" or lead with subject).
8. Restatement: heading echoed by line 1; lead/closing paragraph summary. State once; summaries at doc scale only (abstract/TL;DR/README p1).
9. Justification rider: fact+benefit ("kind-sorted so collector stays legal"). Say what code does; reasons go in design/narrative docs.
10. Decorative verbs: verb not naming event or impossible for inanimate subject. Colorful ("ids ride", "note lands"->appear); impossible plain ("dfn names arg", "count takes items", "settings load"->actor/imperative/passive); mental (`want/need/decide/respect/rely on/invent`); ownership/comms (`own/assign/carry/ship/record/respond`, structural `reads as`). OK: real action ("holds value", "`watch` polls"), perceptual ("read as bright"), whiteboard idioms ("walk tree", "goes stale", "costs O(n)"). Whiteboard test. (`land`/`shape` below.)
11. Audience misjudged: name audience; cut knowns; define local terms or use plain words. Explaining known: daily terms ("air conditioning, a technology that cools air"), instant inferences, obvious practices. Undefined jargon: local coinages ("glidepath", "carrier", "wisp", codenames); terms of art (CFRunLoop, kqueue, monad) OK.
12. Throat-clearing: openers announcing doc ("This section describes...", "Purpose of...", "In this piece...", "Let's dive into...") or today's-world ("In today's [fast-paced/digital/modern] world...", "...AI landscape..."). Delete; start with subject. README subject=package purpose.
13. Metadiscourse/advertising: stub+`:` ("Core mechanism: `watch`.", "Fix: retry."->full sentence); teaser pivot ("here's where it gets interesting", "X, but main event is Y", "real story is..."->facts in order); appraisal preamble ("worth being precise", "key point", "what's interesting", "crucially"->delete).
14. Not-X-but-Y: "It's not X, it's Y", "isn't just X, it's Y", "not X, but Y". State directly.
15. Rhetorical questions: never in headings/prose (GDS bans FAQs); state fact.
16. Forced symmetry & over-structuring: 3 adjectives, 3 pros/cons, 5 steps, equal sections, matching openers (distrust 3/5); headers/tables/bullets on 1-screen doc (headers=navigation; bullets for parallel facts only).
17. Agent defocusing: artifact-as-agent hides person ("tests shaped", "PR introduces", "design lets you"->person "I added..." or behavior "`connect` retries"; UI: "override `--x` on `[ui]`", not "`[ui]` can change `--x`"); recipient-as-subject puts beneficiary with `gets/gains/receives` + doer in `via/through/thanks to` or dropped->name actor or new state ("new process listens on fresh ports").
18. Decoration: emoji/ornamental unicode. ASCII unless asked (`->`, words).
19. False depth: fancier restatement, obvious points, "it depends". Give specifics: identifiers, numbers, edge cases, failures.

slopometer numbers tells as above. New tell: next number; mark 2nd passage if short. Use "you", imperative ("Run the tests"), active voice.

## Banned words

Plain: utilize/leverage->use; enhance/optimize (unless literally optimizing)->improve; comprehensive->complete; robust->strong; facilitate->help; seamless->smooth; empower->let/help; foster->encourage.
Banned: streamline, pivotal, "a testament to", realm, landscape (metaphorical), navigate (metaphorical), delve, myriad, plethora, paradigm, synergy, holistic, catalyze, juxtapose, tapestry, embark, endeavor, encompass, multifaceted, elucidate, nuanced (filler), minted (metaphorical).
Hidden jargon: land/landed->merged/committed/pushed/released/appears; shape/shaped (OK geometry/array/tensor)->structure/format/adapted/copied/informed; invariant->rule/guarantee unless none plainer; `-bearing`->plainer form.

## Doc types

- Docstrings: line 1=what fn does (usually all); never hard-wrap prose (Python `"""..."""` or Rust `///`; single `\n` only for code, lists, tables, headings, doctests); params/returns in docments; guarantees/edges/errors only if callers need; no signature echo.
- Comments: rare; only what code can't show, beside it (`coding_patterns`).
- READMEs: docstring style; p1 (purpose+audience), install, minimal example; no history/sales; README/index/module=purpose+workflows, edges/errors in notebooks/docs; new section only if usage changes.
- API/changelogs: 1 entry/behavior; reasons in design docs.
- PRs/commits: behavior change first, who did what, reviewer needs ([`write-summary`](../write-summary/SKILL.md)).

Formatting: 1 line/para (soft-wrap). Backtick code: functions, params, paths, packages (`fastcore`), literal syntax (`to_html`, `{=html}`).

## Rewriting high-scoring documentation

High slopometer score: re-explain from scratch, never patch words to game score. Aim <4 (<4 != clear/accurate/complete). Reread as reader; never search for tells. Keep clear informality/contractions/humor (slop=strained metaphors/coinages); don't flatten voice or invent persona.

Order:
- Facts: read code+examples; audience/goals; list substantive points (capabilities, responsibilities, I/O, identifiers, defaults, guarantees, exclusions, edges, failures, context); verify against code, flag wrong/uncertain claims.
- Draft: drop old wording/coinages; write from facts in reader order; name actors, introduce before use, state guarantees directly.
- Context: keep problem, relationships, prerequisites, setup, protocol distinctions, usage reasoning; cut sales.
- Coverage: keep every substantive point (dedupe repeats, keep moved facts findable, keep uncertain detail); flag omissions; correct/report false claims.
- Descriptions: notebook first blockquote renders standalone; keep full scope (don't collapse NDJSON transport, control routing, deferred tool results into "Communicate through stdin/stdout").
- Verify: reread beside examples before scoring; notebooks follow `fastship.notebooks` (edit `ship/`, export, test; leave code unchanged unless asked; rerun stale outputs).
- Rescore: fresh pass after audit; never edit from intermediate scores; report score, words, findings, tests; reconsider if high; don't dismiss as false positives.
- Delegated: give rules+bounded slice; require corrections, omissions, verification, final score; review against original+code (<4 != review).

`check_docs` checks text via separate model; run only if asked.
<!-- End verbatim copy. -->
