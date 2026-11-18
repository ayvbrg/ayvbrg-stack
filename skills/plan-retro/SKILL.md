---
name: plan-retro
description: Review completed and discarded plans for repeated misunderstandings, waits, and checks worth encoding.
---

# Learn from finished plans

A retro proposes changes to the agent's **environment** (its checks, standards, steering files, tools, and access) so the next plan avoids a **repeated** failure or wait.

## Steps

1. Read [plan-spec](../plan-spec/SKILL.md) and the tracker. Run `rg --files --hidden .plans/done .plans/discarded -g 'plan.md' | sort` and read each selected plan's `plan.md`, `spec.md`, ticket progress, and the handoff notes and inbox entries behind its waits. For a linked PR, run `gh pr view "$URL" --json title,body,comments,reviews,files,mergedAt` or `gh pr checks "$URL"` when a field answers a concrete question. Read agent history under the [transcript rule](../../rules/transcripts.md). Done when every selected plan's Journal, Delivery, and Resolution are read.

2. Compare request wording, acceptance, actual checks, review corrections, abandoned approaches, and handoffs. Collect candidates under each [lens](#lenses). Done when every lens has been applied to every selected plan.

3. Keep a candidate that is **repeated**: at least two concrete examples from the records. A single unusual failure stays a plan-local lesson.

4. Route each kept candidate to its [destination](#destinations). Propose the smallest edit that would have changed the outcome; name its owner and how to verify it. Load `writing-for-agents` before wording an edit to a skill or steering file.

5. Present the candidates in order of severity, the plan time or rework the repeat cost, each with its examples. Proposals are the output. Skills and finished plans change on the user's approval, and a dated note goes under `.plans/retros/` when the user asks to keep one.

## Lenses

- **Misunderstanding**: the plan built something other than the request, or learned its acceptance late.
- **Wait**: the plan stalled on a person, CI, a review, access, or another session.
- **Navigation**: the plan spent long finding a file or fact, or tripped on a hidden dependency between files. A navigation pointer would have shortened it.
- **Guardrail**: the agent made a mistake an automated check could have caught. Read the repo's own check commands and CI workflow first, so an existing check that sits unwired or silently broken is the finding. A repo where no hook or CI job runs lint, typecheck, or tests is itself a finding.
- **Standards**: review caught the same correction again, or missed it.
- **Steering**: an instruction in `AGENTS.md`, `CLAUDE.md`, or a skill that the plans show to be a no-op, or that a check or review standard would enforce better. Propose its removal or move.
- **Tool economy**: an expensive tool call or token-inefficient tooling that the plans kept paying for.
- **Information access**: a crucial fact the agent could not reach, such as dev server logs or read-only access to a third-party service.

## Destinations

Choose the strongest mechanism the candidate allows, per [encode lessons in structure](../principle-encode-lessons-in-structure/SKILL.md):

- **Check**: a mechanical violation (a fixed syntactic pattern, a banned API, an import shape, a file-location rule) gets a deterministic check: a rule in the repo's linter, a pre-commit hook, or a CI job, whichever its existing guardrail makes cheapest. Default to building the check over writing the rule.
- **Review standard**: a judgement call (cross-file consistency, fit with the surrounding style) goes to the standards the reviewer reads, such as `CODING_STANDARDS.md`. The reviewer holds only the diff, so it has the context to enforce them.
- **Plan tooling**: a misunderstanding or wait goes to the plan skill, tracker template, test, or command that shaped it.
- **Skill or doc**: reference the agent needs only sometimes, reached by a pointer. Extend an existing doc before writing a new one.
- **`AGENTS.md` / `CLAUDE.md`**: loaded on every turn, so reserve them for navigation pointers.
