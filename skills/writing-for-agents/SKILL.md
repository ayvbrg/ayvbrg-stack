---
name: writing-for-agents
description: Writing documents for agents. Use when creating or editing skills, or modifying AGENTS.md or CLAUDE.md.
---

Reference for any document an agent consumes: a skill, an `AGENTS.md` / `CLAUDE.md`, a doc reached by a pointer. The packaging differs; the writing does not. The same levers make each one predictable: the agent takes the same _process_ every run, not the same output.

When the document is a skill, also read [`SKILL-MECHANICS.md`](SKILL-MECHANICS.md) for frontmatter, invocation choice, and router skills.

## Context pointers

A **context pointer** is a reference held in the agent's context that names out-of-context material and encodes the condition for reaching it: a skill's description, or an `AGENTS.md` line naming a doc. The pointer's _wording_, not its target, decides when and how reliably the agent reaches the material. A must-have target behind a weakly worded pointer is a variance bug: sharpen the wording first, and inline the material only if that fails.

A pointer states what the material is and lists the **branches** that should trigger it (a branch is a distinct case the document handles, so different runs take different paths through it). An always-loaded pointer costs on every turn, so prune it harder than the body:

- **Front-load the leading word**, where it does its triggering work.
- **One trigger per branch.** Synonyms renaming one branch are that branch written twice; keep only genuinely distinct branches.
- **Cut identity the body already carries.**

## The two loads

Every document and pointer spends one of two budgets:

- **Context load**: always-loaded material (an `AGENTS.md` line, a skill description) spends the agent's tokens and attention every turn, whether or not it fires.
- **Cognitive load**: the human must know which documents exist and when to reach for each; the human is the index. This is the price of human agency, not a cost to minimise: spend it where human judgement matters, remove it where it does not.

Material behind a pointer escapes context load at the price of the pointer's line; material with no pointer rides entirely on cognitive load.

## Information hierarchy

A document holds **steps** (ordered actions the agent performs) and **reference** (definitions, rules, facts consulted on demand), in any mix: all steps (a recipe), all reference (a review's rules, this skill), or both. The core decision is where each piece sits on the **information hierarchy**, ranked by how immediately the agent needs it:

1. **In-file step**: the primary tier, what the agent does, in order.
2. **In-file reference**: consulted on demand. A flat peer-set (every rule of a review on one rung) is a fine arrangement, not a smell.
3. **Disclosed reference**: a separate file behind a context pointer, loaded only when the pointer fires. It ranges from a sibling file in the same folder to fully external reference that lives anywhere and any document can point at.

Push too little down and the top bloats; push too much and you hide material the agent needs. That tension is the whole decision.

**Progressive disclosure** moves material down the ladder, behind a pointer, to protect the hierarchy; saving tokens is secondary. Branching is the cleanest test: inline what every branch needs, disclose what only some branches reach. In-file reference that should be disclosed buries the steps and makes attending to them a coin-flip, a variance lever as well as a legibility one.

**Co-location** decides what sits beside a piece once the ladder has placed it: a concept's definition, rules, and caveats under one heading, so reading one part brings its neighbours. Test: the document reads like documentation written for the agent. (Scattering fragments one meaning across many places; duplication repeats one meaning in two.)

**Sprawl** is a document too long even when every line is live and unique: attention thins, and every extra line is one more to keep relevant. Cure it with the ladder: disclose reference behind pointers, and split by branch or sequence so each path carries only what it needs.

## Steps and completion criteria

Every step ends on a **completion criterion**, the condition that tells the agent the work is done. Two properties make it a lever:

- **Clarity**: can the agent tell done from not-done? A vague bound ("understanding reached") invites **premature completion**: attention slips to _being done_. The visible **post-completion steps** pull; the criterion's clarity resists. **Sharpen the bound first** (local and cheap). Only if it is irreducibly fuzzy _and_ you observe the rush, hide the later steps by splitting the sequence, which works only across a real context boundary (a hand-off or subagent dispatch; an inline call leaves the later steps in context).
- **Demand**: how much it requires. "Every modified model accounted for" forces thorough work where "produce a change list" does not. Demand drives **legwork**, the digging latent in the wording rather than written as a step. It is not step-bound: "every rule applied" binds flat reference as "every step done" binds a sequence, which is how an all-reference document carries an exhaustiveness bar.

The strongest criteria are both checkable and exhaustive.

## When to split

Splitting spends one of the two loads, so split only when the cut earns it:

- **By sequence**: when the post-completion steps tempt the agent to rush the current one, keeping them out of view drives more legwork on it. Conversely, merging sequences exposes each step to what follows and invites premature completion.
- **By invocation**, skill-specific: see [`SKILL-MECHANICS.md`](SKILL-MECHANICS.md).

## Leading words

A **leading word** is a compact concept from the model's pretraining that the agent thinks with while running the document (_lesson_, _fog of war_, _tracer bullets_). Repeated as a token, never as a sentence, it accumulates a distributed definition and anchors a region of behaviour in the fewest tokens by recruiting priors the model already holds. A coined word works if clearly defined, but recruits no priors, so you pay in definition tokens what a pretrained word gives free; reach for an existing word first.

It anchors twice: in the body, _execution_ (the agent reaches for the same behaviour wherever the word appears, and in flat reference it focuses attention on a class of thing to look for); in a pointer, _invocation_ (when the same word lives in your prompts, docs, and codebase, the agent links that shared language to the material and reaches it more reliably).

Assume every document carries restatements that leading words retire, and hunt them: a triad spelled out at three sites, a pointer spending a sentence on one idea.

- "fast, deterministic, low-overhead" → _tight_ (a _tight_ loop).
- "a loop you believe in" → _red_, turning a fuzzy gate into a binary observable state (the loop goes _red_ on the bug, or it doesn't).

Each refactor wins twice: fewer tokens, and a sharper hook for the agent's thinking.

**Negation** is the failure mode beside this lever. A prohibition drags the forbidden behaviour into context and makes it _more_ available: _don't think of an elephant_, and the elephant is all there is. The negation is a weak modifier the strongly activated concept overruns, so the ban half-reads as an instruction. Prompt the **positive** target ("write one-line comments") so the banned behaviour is never spoken. Keep a prohibition only as a hard guardrail you cannot phrase positively, and pair it with the positive target.

## Pruning

- Keep each meaning in a **single source of truth**, so changing the behaviour is a one-place edit. **Duplication** (one meaning in several places) costs maintenance and tokens and inflates the meaning's rank on the ladder. It is the accidental inverse of a leading word, which repeats a token on purpose, never the meaning.
- The **environment** is a source of truth too (`package.json` scripts, config files, directory layout, `--help` output). A document restating it is a **cache**, earning its load only when the lookup is expensive. Cache what looking cannot find: the unwritten convention, the reason behind a choice, the gotcha no config confesses. Leave one-file, one-command lookups to the environment, where they cannot go stale.
- Check every line for **relevance** to what the document does. A line loses it by never bearing on the task (exposition, or a branch that should be disclosed) or by going stale as the behaviour or world changes. Shorter documents stay relevant more easily. Without pruning, the default fate is **sediment**: stale layers that settle because adding feels safe and removing feels risky.
- Hunt **no-ops** sentence by sentence: an instruction the model already obeys by default pays load to say nothing. The test (does it change behaviour versus the default?) is model-relative, not reader-relative, so settle disagreements by running the document, not by debate. Delete a failing sentence whole rather than trimming words. The test also grades leading words: one too weak to beat the default (_be thorough_ when the agent is already thorough-ish) is a no-op, fixed by a stronger word (_relentless_), not a different technique.
