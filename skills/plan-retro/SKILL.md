---
name: plan-retro
description: Retro over finished plans. Review done and discarded plans for repeated misunderstandings, waits, and checks worth encoding.
---

# Learn from finished plans

A retro proposes changes to the agent's environment (checks, standards, steering files, tools, and access) so the next plan avoids a repeated failure or wait.

1. **Read** [plan-spec](../plan-spec/SKILL.md), the tracker, and each selected plan in `done` or `discarded`: its Journal, Delivery, Resolution, spec, tickets, and the handoffs and inbox entries behind its waits. Read a linked PR with `gh pr view` only when a field answers a concrete question, and transcripts under the [transcript rule](../../rules/transcripts.md).
2. **Compare** request wording, acceptance, the checks that ran, review corrections, abandoned approaches, and handoffs through every lens below.
3. **Keep a repeat.** A candidate needs at least two concrete examples. A one-off stays a plan-local lesson.
4. **Route** each candidate to the strongest destination it allows, per [encode lessons in structure](../principle-encode-lessons-in-structure/SKILL.md). Propose the smallest edit that would have changed the outcome, with its owner and how to verify it. Load `writing-for-agents` before wording a skill or steering edit.
5. **Present** candidates by severity, the time or rework each repeat cost, with their examples. Edit skills and finished plans only on the user's approval, and write a note under `.plans/retros/` only when asked.

**Lenses.**

- **Misunderstanding:** the plan built something other than the request, or learned its acceptance late.
- **Wait:** the plan stalled on a person, CI, a review, access, or another session.
- **Navigation:** finding a file or fact took long, or a hidden dependency tripped the plan.
- **Guardrail:** an automated check could have caught the mistake. An unwired or broken existing check, or a repo with no lint, typecheck, or test gate, is itself the finding.
- **Standards:** review caught the same correction again, or missed it.
- **Steering:** an instruction in `AGENTS.md`, `CLAUDE.md`, or a skill is a no-op, or a check would enforce it better.
- **Tool economy:** an expensive call or token-heavy tool the plans kept paying for.
- **Information access:** a crucial fact the agent could not reach, such as dev server logs.

**Destinations.**

- **Check:** a mechanical violation gets a lint rule, pre-commit hook, or CI job, whichever the repo makes cheapest. Prefer building the check over writing the rule.
- **Review standard:** a judgment call goes to the standards the reviewer reads, such as `CODING_STANDARDS.md`.
- **Plan tooling:** a misunderstanding or wait goes to the plan skill, tracker template, test, or command that shaped it.
- **Skill or doc:** reference needed only sometimes, reached by a pointer. Extend an existing doc first.
- **`AGENTS.md` or `CLAUDE.md`:** loaded every turn, so only navigation pointers.
