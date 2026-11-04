# Choosing a skill

The default answer is [ayvbrg-mode](../../ayvbrg-mode/SKILL.md). It matches the task to a playbook and runs the other skills when its steps need them. Name a skill directly when the user wants one part of that work on its own.

Read the skill's `SKILL.md` before you recommend it. Its description wins when it disagrees with this table. A skill directory missing from this table routes by the description in its frontmatter.

## By intent

| The user wants to | Skill |
| --- | --- |
| Do any non-trivial task with rigor | [ayvbrg-mode](../../ayvbrg-mode/SKILL.md) |
| Run a large or cross-cutting change, or one to review after stepping away | [figure-it-out](../../figure-it-out/SKILL.md) |
| Know how code works now, or where new code belongs | [how](../../how/SKILL.md) |
| Know why code has this shape, or where a number came from | [why](../../why/SKILL.md) |
| Understand a change or subsystem in plain language | [teach](../../teach/SKILL.md) |
| See the current topic as a diagram or sketch | [show-me](../../show-me/SKILL.md) |
| Hear the last reply again in plain words | [bro](../../bro/SKILL.md) |
| Catch up on their own recent work | [recall](../../recall/SKILL.md) |
| Hand the current conversation to a fresh session | [handoff](../../handoff/SKILL.md) |
| Settle types, interfaces, or module boundaries before code | [architect](../../architect/SKILL.md) |
| Answer a design question with a throwaway build | [prototype](../../prototype/SKILL.md) |
| Stress-test a plan or idea by interview | [grilling](../../grilling/SKILL.md) |
| Sharpen project terms, a `CONTEXT.md`, or an ADR | [domain-modeling](../../domain-modeling/SKILL.md) |
| Get several attempts at one brief, merged into the best | [arena](../../arena/SKILL.md) |
| Run parallel workers over slices of one job | [swarm](../../swarm/SKILL.md) |
| Assign one bounded task to a subagent or named model | [delegate](../../delegate/SKILL.md) |
| Review a diff or PR | [interrogate](../../interrogate/SKILL.md) |
| Update an old PR against current target-branch behavior | [modernise](../../modernise/SKILL.md) |
| Know what a small diff could break outside itself | [blast-radius](../../blast-radius/SKILL.md) |
| Fix a bug test-first when a cheap local test exists | [tdd](../../tdd/SKILL.md) |
| Remove AI-written patterns from a code diff | [deslop](../../deslop/SKILL.md) |
| Clean the comments in a diff before review | [no-comments](../../no-comments/SKILL.md) |
| Clean AI tells out of prose | [unslop](../../unslop/SKILL.md) |
| Write docs, an RFC, a README, a PR description, or a commit message | [technical-writing](../../technical-writing/SKILL.md) |
| Write a skill, `AGENTS.md`, or other agent-facing instructions | [writing-for-agents](../../writing-for-agents/SKILL.md) |
| Commit, push, or open a PR | [commit-push](../../commit-push/SKILL.md) |
| Shape a branch so a reviewer can read it | [make-pr-easy-to-review](../../make-pr-easy-to-review/SKILL.md) |
| Capture an idea as a draft plan | [plan-add](../../plan-add/SKILL.md) |
| Turn a settled draft into a spec and tickets | [plan-write](../../plan-write/SKILL.md) |
| Execute or resume a plan by ID | [Autopilot playbook](../../ayvbrg-mode/playbooks/autopilot.md) |
| See plan states, blockers, and next actions | [plan-status](../../plan-status/SKILL.md) |
| Reconcile open plans with PRs, CI, and reviews | [plan-sync](../../plan-sync/SKILL.md) |
| Learn from finished and discarded plans | [plan-retro](../../plan-retro/SKILL.md) |
| Plan work too large for one session as decision tickets | [wayfinder](../../wayfinder/SKILL.md) |
| Keep a decision log during a long run | [show-me-your-work](../../show-me-your-work/SKILL.md) |
| Look up current library or API documentation | [context7-docs](../../context7-docs/SKILL.md) |
| Search the web or fetch a known page | [exa-web-search](../../exa-web-search/SKILL.md) |
| Research a question from primary sources | [research](../../research/SKILL.md) |
| Query production data or telemetry | [access-production-data](../../access-production-data/SKILL.md) |
| Drive a browser or Electron app | [agent-browser](../../agent-browser/SKILL.md) |
| Give agents a scripted way to drive the app and prove behavior | [create-verification-skill](../../create-verification-skill/SKILL.md) |
| Bring a verification skill back in line with the app | [maintain-verification-skill](../../maintain-verification-skill/SKILL.md) |
| Set a workspace's plan, domain-doc, and worktree preferences | [setup-ayvbrg-skills](../../setup-ayvbrg-skills/SKILL.md) |
| Create or repair the local `.plans` tracker | [plan-init](../../plan-init/SKILL.md) |
| Capture a repeatable workflow as a workspace playbook | [automate-me](../../automate-me/SKILL.md) |
| Turn a finished session's lessons into skill edits | [reflect](../../reflect/SKILL.md) |
| Stop agents from repeating a mistake in this repo | [correct](../../correct/SKILL.md) |
| Find their way around this catalog | [ayvbrg-help](../SKILL.md) |

| Sharpen a request without executing it | [sharpen](../../sharpen/SKILL.md) |
| Confirm how the agent understood the task | [in-your-own-words](../../in-your-own-words/SKILL.md) |
| Catch up on this conversation | [ketchup](../../ketchup/SKILL.md) |
| Catch up on this conversation as a short video | [ketchup-video](../../ketchup-video/SKILL.md) |
| Write or review TypeScript | [typescript-best-practices](../../typescript-best-practices/SKILL.md) |
| Create a code-linked formal verification skill | [create-formal-verification-skill](../../create-formal-verification-skill/SKILL.md) |
| Check a formal skill for code drift | [maintain-formal-verification-skill](../../maintain-formal-verification-skill/SKILL.md) |
| Explore a TLA+ model and draw counterexamples | [statechart](../../statechart/SKILL.md) |
| Interview a design and record ADRs | [grill-with-docs](../../grill-with-docs/SKILL.md) |

## Close calls

- **how, why, teach.** `how` explains what the code does. `why` explains the reasons. `teach` runs both and explains the result plainly.
- **teach, show-me, bro.** `teach` explains a body of work. `show-me` draws the current topic. `bro` restates only the last message.
- **arena, swarm, delegate.** `arena` gives every worker the same brief and merges the best parts. `swarm` splits one job across workers and returns one report. `delegate` hands one task to one worker.
- **interrogate, blast-radius.** `interrogate` reviews changed behavior through relevant callers, dependencies, and contracts beyond the diff. `blast-radius` focuses on what a change could break elsewhere and the assumptions that make it safe.
- **architect, prototype.** `architect` compares designs for types and boundaries. `prototype` builds something disposable to answer one design question.
- **grilling, grill-with-docs.** Both run the same interview. [grill-with-docs](../../grill-with-docs/SKILL.md) also writes ADRs and a glossary as it goes.
- **deslop, unslop, no-comments.** `deslop` edits code. `unslop` edits prose. `no-comments` edits code comments.
- **plan-add, plan-write, to-spec, to-tickets.** `plan-add` captures a draft. `plan-write` writes that draft's spec and tickets in the local tracker. [to-spec](../../to-spec/SKILL.md) and [to-tickets](../../to-tickets/SKILL.md) write a spec or tickets from the current conversation and publish them to the project's configured tracker.
- **wayfinder, Multi-phase plan, figure-it-out.** `wayfinder` maps work that exceeds one session as decision tickets. The Multi-phase plan playbook writes one plan with a spec and tickets, and stops before code. `figure-it-out` designs and executes one rigorous run.
- **recall, handoff, Session pickup.** `recall` rebuilds the user's own context across recent sessions. `handoff` summarizes this conversation for the next session. The Session pickup playbook resumes another agent's branch or transcript.
- **commit-push, Babysit, Shipping.** `commit-push` publishes the branch and PR. The Babysit playbook drives an open PR to merge-ready. The Shipping playbook verifies and lands it.
- **reflect, correct, automate-me.** `reflect` edits existing skills from one session's lessons. `correct` replaces a repeated mistake with a check that fails on it. `automate-me` records a workflow as a new playbook.
- **context7-docs, exa-web-search, research.** `context7-docs` answers from a library's documentation. `exa-web-search` finds or fetches web pages. `research` runs a sourced study into the shared vault.

## Reference skills

Workflows read these, and a user rarely invokes them: [plan-spec](../../plan-spec/SKILL.md) defines the `.plans` contract, and each `principle-*` skill holds one rule from the Principles section of [ayvbrg-mode](../../ayvbrg-mode/SKILL.md).

## Outside this catalog

Installed plugin skills and the harness's system skills live outside this repository. Route to one by the description the harness lists for it.

For verified ready PRs, use [Autopilot playbook](../../ayvbrg-mode/playbooks/autopilot.md). Ayvbrg-mode routes full-autopilot requests to the full playbook for an authorized build-to-merge queue, stack requests to the stack playbook for a chain you land yourself, and Orchestrate requests to its playbook for a standing multi-day program.
