---
name: write-prose
description: "How to write narrative prose that reads as though a person wrote it: read before writing messages to users or colleagues, blog posts, essays, announcements, tutorials and explanatory guides, or anything else with the author's voice. write-docs covers reference prose."
---

# Write prose

Copied word for word from the module docstring of Answer.AI's [`write_prose.py`](https://github.com/AnswerDotAI/aai-pyskills/blob/e8ccf1413cba075bf03cf89bfb4f3e0d3c5ddc7e/aai_pyskills/write_prose.py) at that commit, with the shared tells from [`_writing.py`](https://github.com/AnswerDotAI/aai-pyskills/blob/e8ccf1413cba075bf03cf89bfb4f3e0d3c5ddc7e/aai_pyskills/_writing.py) filled in, under the [Apache 2.0 license](../../ANSWERAI-LICENSE). The only edit links the names of the sibling writing skills to their local copies.

<!-- Begin verbatim copy of write_prose.py's module docstring. -->

How to write narrative prose that reads as though a person wrote it: read before writing messages to users or colleagues, blog posts, essays, announcements, tutorials and explanatory guides, or anything else with the author's voice. [write-docs](../write-docs/SKILL.md) covers reference prose.

# Writing Prose That Doesn't Sound Like AI

Standard for narrative prose, talks, user/colleague messages: The Economist. Reference prose: [`write-docs`](../write-docs/SKILL.md).

Good:

> No form of emissions reduction, though, can quickly bend the current trajectory.[1][2] Endurance is what remains.[3][12] Making air conditioning more efficient, cheap and widespread[9] saves lives[5] and fits well with other policy goals, like making clean electricity cheap to produce and consume.[6] Ten years ago a commitment to phase out the fluorinated gases in cooling systems was reached in Kigali, the capital of Rwanda.[7][8] There is scope for extra international efforts to improve the machinery that uses them.[6][8] This could double the cooling benefit of phasing out the gases.[5]

Bad:

> In this piece, we'll dive deep into the fascinating world of cooling![1] 🌡️[13] Here's the thing:[2] emissions reduction alone **isn't going to cut it**. In today's rapidly-warming world,[1] it's not about quick fixes — it's about *endurance*.[3] When it comes to[4] air conditioning, a technology that cools indoor air,[16] one might argue[4] that a comprehensive, holistic approach — making units more efficient, more affordable, and more accessible[9] — could potentially help save countless lives in some cases,[5] while seamlessly aligning with broader policy goals like fostering[6] clean, affordable electricity for all, and also, it's worth noting,[4] building on the pivotal commitment to phase out fluorinated gases that was reached ten years ago in Kigali — the vibrant capital of Rwanda —[7] a commitment that has reshaped the landscape of cooling policy and continues to empower stakeholders[8] across the realm of climate diplomacy.[7]
>
> But here's where it gets really exciting.[2] 🤯 The Kigali deal isn't just a treaty — it's a **game-changer**.[3] Here's what's fascinating:[2] the machinery that leverages[6] these gases gets a myriad of enhancements via this framework,[8] consistent with the glidepath,[16] which could unlock further benefits, and which, honestly,[4] may potentially double the cooling upside of phasing them out, depending on context.[5][7] Getting there is just[10] a matter of commitment. The reason is simple:[7] demand keeps rising, and real progress rides on[17] frameworks like these. Furthermore, as we can see,[4] the journey ahead is a rich tapestry of innovation: the tech we build, the deals we strike, the grids we green[12] — a testament[6] to what we can achieve when we navigate this challenge together. In conclusion:[4] the bottom line?[11] Endurance is the name of the game — in other words, success is all about sticking with it for the long haul.[12] 💪

`[n]` marks tells; in both passages, 2nd=problem, 1st=fix. Unshown: 14, 15.

1. Throat-clearing: openers announcing doc ("This section describes...", "Purpose of...", "In this piece...", "Let's dive into...") or today's-world ("In today's [fast-paced/digital/modern] world...", "...AI landscape..."). Delete; start with subject.
2. Metadiscourse/advertising: stub+`:` ("Core mechanism: `watch`.", "Fix: retry."->full sentence); teaser pivot ("here's where it gets interesting", "X, but main event is Y", "real story is..."->facts in order); appraisal preamble ("worth being precise", "key point", "what's interesting", "crucially"->delete).
3. Not-X-but-Y: "It's not X, it's Y", "isn't just X, it's Y", "not X, but Y". State directly.
4. Filler: noting ("note that", "worth/important to note", "notably/importantly/interestingly", "keep in mind"->delete); transitions ("Furthermore/Moreover/Additionally/In conclusion/To summarize/When it comes to/In the realm of"->use "and"/"also" or lead with subject). Also cut "As we can see/mentioned earlier"; "One might argue"; "A [comprehensive/holistic/nuanced] approach"->"an approach"; "honest/honestly/to be honest" (nearly always); "deliberately/intentionally/carefully/thoughtfully" (keep only if accident would be suspected, e.g. "deliberately empty").
5. Hedging: "may/might/potentially/in some cases/should generally". State truth or direct uncertainty ("undefined with concurrent writers"). Worst offender.
6. Inflated diction: puffed-up words (see Banned).
7. Tacked-on clauses & consequence glue: em dash (` - `,` -- `), `;`, `:`, `, and`, `, which`, or trailing `, so` / same-sense `, and` ("cache is warm, and calls are fast") restating/implying prior clause (list/example `:` OK; label+list=restatement). Rebuild from reader needs, never split or swap `, because`. No em dashes; `;`/`:` rare. Avoid `so/which/but/and` sprawl (join only when connection is the point) and explanation colons joining 2 clauses ("no gaps: every failure..."->"...because...").
8. Agent defocusing: artifact-as-agent hides person ("tests shaped", "PR introduces", "design lets you"->person "I added..." or behavior "`connect` retries"; UI: "override `--x` on `[ui]`", not "`[ui]` can change `--x`"); recipient-as-subject puts beneficiary with `gets/gains/receives` + doer in `via/through/thanks to` or dropped->name actor or new state ("new process listens on fresh ports"). Pairs with oblique ref ("ones that landed" vs "our new tests") and narrative compression ("Your tests shaped...")->actors/events.
9. Forced symmetry & over-structuring: 3 adjectives, 3 pros/cons, 5 steps, equal sections, matching openers (distrust 3/5); headers/tables/bullets on 1-screen doc (headers=navigation; bullets for parallel facts only).
10. Minimizing "just": softener ("just a wrapper/works"). Usually delete; "only" for real restriction.
11. Rhetorical wrap-up: closing question.
12. Restatement: heading echoed by line 1; lead/closing paragraph summary. State once; summaries at doc scale only (abstract/TL;DR/README p1). Cut lead summaries, closing recaps (strongest LLM habit; end on last fact), intra-sentence echoes, label+list duplicates (cut weaker side of `:`).
13. Decoration: emoji/ornamental unicode. ASCII unless asked (`->`, words). Body bold/italics: VERY sparingly.
14. Monotone rhythm: topic/elaboration/example/wrap-up loop. Vary length; real writing is lumpy.
15. False depth: fancier restatement, obvious points, "it depends". Give specifics: identifiers, numbers, edge cases, failures.
16. Audience misjudged: name audience; cut knowns; define local terms or use plain words. Explaining known: daily terms ("air conditioning, a technology that cools air"), instant inferences, obvious practices. Undefined jargon: local coinages ("glidepath", "carrier", "wisp", codenames); terms of art (CFRunLoop, kqueue, monad) OK.
17. Decorative verbs: verb not naming event or impossible for inanimate subject. Colorful ("ids ride", "note lands"->appear); impossible plain ("dfn names arg", "count takes items", "settings load"->actor/imperative/passive); mental (`want/need/decide/respect/rely on/invent`); ownership/comms (`own/assign/carry/ship/record/respond`, structural `reads as`). OK: real action ("holds value", "`watch` polls"), perceptual ("read as bright"), whiteboard idioms ("walk tree", "goes stale", "costs O(n)"). Whiteboard test. (`land`/`shape` below.)

Agent defocusing (8, passive): doer=subject, deed=verb for a person's deed ("parser rejects malformed input" hides no person; check 17). Metadiscourse (1, 2, 11, 4 noting): doc scale only (TOC/abstract), like 12. New tell: next number; mark 2nd passage if short.

## Banned words

Plain: utilize/leverage->use; enhance/optimize (unless literally optimizing)->improve; comprehensive->complete; robust->strong; facilitate->help; seamless->smooth; empower->let/help; foster->encourage.
Banned: streamline, pivotal, "a testament to", realm, landscape (metaphorical), navigate (metaphorical), delve, myriad, plethora, paradigm, synergy, holistic, catalyze, juxtapose, tapestry, embark, endeavor, encompass, multifaceted, elucidate, nuanced (filler), minted (metaphorical).
Clusters: cutting-edge, innovative, elevate, intricate, profound, resonate, underscore, harness, cultivate, bolster, cornerstone, game-changer.
Hidden jargon: land/landed->merged/committed/pushed/released/appears; shape/shaped (OK geometry/array/tensor)->structure/format/adapted/copied/informed; invariant->rule/guarantee unless none plainer; `-bearing`->plainer form.
ASD-STE100: active voice, doer=subject, 1 meaning/term, plain words.

Formatting: 1 line/para (soft-wrap). Backtick code: functions, params, paths, packages (`fastcore`), literal syntax (`to_html`, `{=html}`).

## Voice and messages

- Voice: opinions, occasional humor; mostly short sentences, occasional earned longer one (AI writes uniform mid-length/energy); specific ("This is broken", "saves 20 min/deploy", not "improves productivity"; cut topic-swappable paras).
- Messages: answer/change first, support after; no softening opener or "happy to help" closer; "I" sparingly for main change/choice ("I added/changed/decided"), not every sentence; direct UI actions ("Clicking `Chat` opens...", not "Chat mode scopes..."); plain UI names ("status circle at top", "unique folders", not "header readiness indicator", "deduplicated parent folders"); no `, and` stacks (7).

`check_prose` checks text via separate model; run only if asked.
<!-- End verbatim copy. -->
