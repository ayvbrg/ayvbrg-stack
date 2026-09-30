---
name: plan-retro
description: Review completed and discarded plans for repeated misunderstandings, waits, and checks worth encoding.
---

# Learn from finished plans

Read [plan-spec](../plan-spec/SKILL.md) and the tracker. Run `rg --files --hidden .plans/done .plans/discarded -g 'plan.md' | sort`; read the selected `plan.md`, `spec.md` when present, ticket progress, and linked PRs. For each reachable PR, use `gh pr view "$URL" --json title,body,comments,reviews,files,mergedAt` and `gh pr checks "$URL"` only when those fields answer a concrete question. Follow the [transcript rule](../../rules/transcripts.md) before reading agent history. Read session handoff notes and inbox entries relevant to repeated waits.

Compare request wording, acceptance, actual checks, review corrections, abandoned approaches, and handoffs. Identify a repeated failure or wait with at least two concrete examples before proposing a general skill or rule change. Single unusual failures stay as plan-local lessons. Propose the smallest edit to the skill, tracker template, test, or command that would have changed the outcome; name its owner and how to verify it. Do not silently rewrite skills or alter finished plans. Save a dated local note under `.plans/retros/` only when the user asks to keep one; otherwise return the evidence and proposal in the reply.
