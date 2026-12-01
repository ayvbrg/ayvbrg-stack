# Pstack for Codex and Claude Code

This catalog ports [upstream pstack](https://github.com/cursor/plugins/tree/ca782ed8b3c2c521cead8e1720d55c3a5dbf2347/pstack) to Codex and Claude Code. Either main agent can call the other CLI through [Delegate](skills/delegate/SKILL.md). `ayvbrg-mode` is the local name for `poteto-mode`. Core skill behavior follows the pinned upstream source. CLI adaptations live directly in the affected skills; Delegate owns model selection and subagent transport.

## Start a task

Invoke `$ayvbrg-mode` in Codex or `/ayvbrg-mode` in Claude Code when you want its workflows. Use the same syntax for another skill's name.

```text
$ayvbrg-mode Add resumable uploads. Verify recovery after an app restart
and open a PR with the evidence. Leave it open for review.
```

Use `$how` for a traced explanation, `$why` for rationale from the commit and PR record, `$architect` for design, and `$interrogate` for an adversarial multi-model review in which only findings proven by a run survive. `$teach-me` explains how the current change or subsystem works and why it was built that way. `$bro` restates the last response simply. Ask `$ayvbrg-help` which skill or playbook fits a task, or how to repair a run that went wrong.

The mode selects investigation, feature, bug-fix, refactoring, performance, prototype, verification, and delivery playbooks. Read the selected playbook for its complete steps. State any narrower stopping point in the request.

Use `dispatch plan <plan-id>` in the mode to run a plan through [Full-stop](skills/ayvbrg-mode/playbooks/full-stop.md), or [Full-send](skills/ayvbrg-mode/playbooks/full-send.md) when the request grants merges. The [local tracker](skills/setup-ayvbrg-skills/issue-tracker-local.md#plan-execution) supplies the spec and ticket graph, implemented on one integration branch.

Plan a change with [plan-add](skills/plan-add/SKILL.md), [grill-with-docs](skills/grill-with-docs/SKILL.md) when the plan is fuzzy, and [plan-write](skills/plan-write/SKILL.md), which leaves one `.plans/<state>/<slug-id>/` folder with `plan.md`, `spec.md`, and tickets. Later, `dispatch plan <plan-id>` runs the plan through Full-stop.

Use [Automate me](skills/automate-me/SKILL.md) to create or revise a repeatable workflow as a workspace playbook. It loads Writing for agents and the target harness documentation before drafting and adds the workflow to the playbook index.

## Configure a workspace

Run `$setup-ayvbrg-skills` once per workspace. It inspects existing configuration, preserves saved preferences, and writes practical defaults for missing plan, domain-doc, and worktree settings under `docs/agents/`. Setup needs no interview. You can also request a change to just the worktree preferences.

[Worktree preferences](rules/worktrees.md) defines how workflows read `docs/agents/worktrees.md`. Delegates use the canonical workspace's configuration. Existing worktrees stay in place, and cleanup discovers them through Git even when they live outside the configured root.

## Configure models

Edit [the delegation table](skills/ayvbrg-mode/references/delegates.md) directly. It records your model choices with explicit model IDs, effort, thinking, fast settings, and the `pi`, `codex`, or `claude-code` runner. Pi rows use provider-qualified IDs such as `openai/gpt-6.1-sol`.

The table stores your model selections. [Delegate](skills/delegate/SKILL.md) translates those selections to the current runner's model and reasoning parameters and checks availability. Defaults do not establish account access. The Claude Code agent definitions and Codex Ayvbrg Agent supply instructions without model pins; the caller selects model and effort through Delegate. Every Codex agent file pins the default tier. Codex Comment Sicko also pins GPT-6.1 Sol in its agent file; that standalone role is separate from Delegate’s saved role selections. A session-only model override does not change saved settings.

## GPT-6 instruction migration

The October 2026 instruction update follows OpenAI's [GPT-6 migration guidance](https://developers.openai.com/api/docs/guides/latest-model) and [skills audit guidance](https://developers.openai.com/blog/rethinking-skills-and-prompts-for-gpt-6-astra). The saved OpenAI roles already use GPT-6 models. The update keeps their workload tiers and effort settings, along with the Claude roles used for independent perspectives.

[Never Block on the Human](skills/principle-never-block-on-the-human/SKILL.md) and [Prove It Works](skills/principle-prove-it-works/SKILL.md) follow the upstream text. The mode's Autonomy section and the Opening a PR playbook keep user-requested checkpoints, planning-only outputs, and publication boundaries explicit.

## Scope

Local plan skills own spec authoring, ticket breakdowns, and plan records. Ayvbrg mode dispatches a written plan through Full-stop or Full-send. [Delegate](skills/delegate/SKILL.md) handles owner dispatch outside Cursor, and [Autonomous run](skills/ayvbrg-mode/playbooks/autonomous-run.md) handles host wakes. Cursor's hosted bot UI remains outside this workflow.

The local planning skills are installed alongside the pstack port. Eleven skills come from [mattpocock/skills at `fe3b143d813e`](https://github.com/mattpocock/skills/tree/fe3b143d813e0d9f0b22531e4e4c5f239745d643/skills): `codebase-design`, `domain-modeling`, `grill-with-docs`, `improve-codebase-architecture`, `prototype`, `research`, `to-spec`, and `to-tickets` from `engineering`, and `grilling`, `handoff`, and `writing-for-agents` from `productivity`. `tdd` is the pstack one. `grill-with-docs` differs from upstream by one setting: agents may invoke it. `grilling` sends each round as an interactive HTML page where upstream sends a chat message. The page runtime, packer, and block reference under its `runtime/` and `references/` are unchanged copies from [html-plan at `88003be1129c`](https://github.com/anthropics/claude-plugins-community/tree/88003be1129c09381d27100b37a8fdc21b3214bf/html-plan/skills/html-plan), under [that repository's licence](HTML-PLAN-LICENSE). `research` files its findings in the configured wiki where upstream writes a Markdown file in the repository. `to-spec` and `to-tickets` name `/setup-ayvbrg-skills` where upstream names its own setup skill. `frontend-design` is an unchanged copy of [anthropics/skills at `e4bb5d960d87`](https://github.com/anthropics/skills/tree/e4bb5d960d87126ff3b3a8af1a104b7db67560ba/skills/frontend-design), under the Apache 2.0 licence in its `LICENSE.txt`. The remaining local utilities are listed separately in [the reference](REFERENCE.md).

## Install and verify

Run `./link-agent-skills.sh` from the checkout intended to provide your active configuration, then `./link-agent-skills.sh check`. See [installation details](REFERENCE.md#installation-and-updates). Publishing a PR does not activate that checkout.

The installer configures Codex and Claude Code. Both load the shared skills, rules, and global instructions. [Delegate](skills/delegate/SKILL.md#choose-the-runner) applies the current host’s transport rules first, then uses native agents, T3 tasks, Herdr or Rex panes, or attached CLI tasks as supported. Delegates default to `ayvbrg-agent` unless the orchestrator selects another definition. Claude Code CLI loads it with `--agent`; Codex CLI receives its instructions in the brief.

Behavioral rules remain Markdown instructions linked from `AGENTS.md` and the relevant skills. [Native Codex rules](https://learn.chatgpt.com/docs/agent-configuration/rules) govern command execution permissions; they do not replace these workflow instructions.

## Selective upstream updates

The original baseline remains `53e579f1481697931fc44f5445171397cfa2b24b`. Selected workflow changes were imported from [pstack at 4e5b1cf2ccb0](https://github.com/cursor/plugins/tree/4e5b1cf2ccb0ea3716f08c8ee0a5856b5ab93536/pstack): stack and Orchestrate, Swarm evidence, Babysit ownership, Shipping lane reuse, append-only decision trails, Architect red flags, measurement checks, and Reflect findings without quotas. The [upstream comparison](https://github.com/cursor/plugins/compare/53e579f1481697931fc44f5445171397cfa2b24b...4e5b1cf2ccb0ea3716f08c8ee0a5856b5ab93536) records the source changes. This is a selective import, not a claim that the entire catalog matches that revision.

Full-send and Full-stop follow upstream pstack's `autopilot-full` and `autopilot-stack` playbooks (operator gates, decision trails, self-proof, per-ticket swarm verification, root audit loop, and ketchup reporting) with Matt Pocock's [implement-spec](https://github.com/mattpocock/skills/blob/abeeaf95660ba9e8b7c753eb38f441ca707a8823/skills/engineering/implement-spec/SKILL.md) ticket-queue topology: a fresh implementer and swarm check per frontier ticket, a serial merger into one integration branch, and a final integration-head verification on the single integration PR. [Full-stop](skills/ayvbrg-mode/playbooks/full-stop.md) stops at verified for the user to land. [Full-send](skills/ayvbrg-mode/playbooks/full-send.md) merges under the user's grant.

[Benchmark checklist](skills/benchmark-checklist/SKILL.md) and [Explain the Number](skills/principle-explain-the-number/SKILL.md) vet measured performance and eval claims. Cursor-hosted bot routines remain excluded.

## October 2026 reconciliation

The catalog was compared against [pstack at `c742dd61706f`](https://github.com/cursor/plugins/tree/c742dd61706fbacc1b95f1a20b7b988cf096ce6c/pstack). [The machine-readable provenance](pstack-provenance.json) maps every local skill, excluded hosted feature, and retained adaptation. The local port carries the upstream Arena, goal-restatement, and measurement improvements while retaining its Codex/Claude transport and local plan-record adaptations. Cursor-only bot UI features remain excluded.

Unattended work uses the task’s existing scope and reasonable reversible defaults. Local setup interviews, repeated approval checks, and redundant access gates are removed. Explicit user stops and host-enforced permissions still apply. See [Never Block on the Human](skills/principle-never-block-on-the-human/SKILL.md).

## November 2026 reconciliation

The catalog was compared skill by skill against [pstack at `bf0c7cd80abd`](https://github.com/cursor/plugins/tree/bf0c7cd80abdbf7fe47b634978a7d1b4071f71a7/pstack). Every core skill (an entry with an `upstreamPath` in [the provenance file](pstack-provenance.json)) now carries the upstream text with the local renames and the adaptations that file lists. Ported from upstream: the one-file `how` and `why`, the retired `how` and `why` model roles, the new arena vendor rule for the cross-judge, Sharpen's prototype sentence, Reflect's model and example text, the Statechart script fixes, and the trimmed principle and workflow prose from upstream's cuts. Interrogate is the upstream adversarial review again; the local review modes and the code-review trigger are gone.

The [`aaeb0ea3a058` update](https://github.com/cursor/plugins/tree/aaeb0ea3a0584995aa8f55ce44c6c5259414b896/pstack) simplifies Architect and Reflect, shortens the principle and writing skills, and brings Windows support to Statechart.

The [`ca782ed8b3c2` update](https://github.com/cursor/plugins/tree/ca782ed8b3c2c521cead8e1720d55c3a5dbf2347/pstack) adds `reframe`, which teaches the expert terms for what you are building and rewrites your description with them.

Kept local, and why:

- `ayvbrg-mode` follows upstream wording, with Delegate in place of Cursor's `Task` tool. `control-ui` and `control-cli` are copied verbatim from `cursor-team-kit`, and UI work picks its browser per the local browser rules. Full-send and Full-stop follow implement-spec, with pstack's swarm verdict and merge rules. Babysit, Shipping, Opening a PR, and Prototype carry local adaptations. Orchestrate is gone, as upstream removed it in `2f87c854fe`.
- `setup-ayvbrg-skills` configures the workspace (`.plans`, domain documents, worktrees) and edits [the delegation table](skills/ayvbrg-mode/references/delegates.md) for models, because this catalog has no Cursor rules file.
- `automate-me` writes a workspace playbook under `docs/agents/playbooks/`, with upstream's transcript mining as an optional step, because personal mode skills are not used here.
- `show-me-your-work` keeps the tracker decision-log location when a workspace has `docs/agents/issue-tracker.md`.
- `bro` keeps the CONTEXT.md ubiquitous-language clause, which pairs with the local domain-modeling skill.
- `watch-pr` and `worktree-audit.sh` keep their local fixes.
- `typescript-best-practices` is removed from the catalog; [Type System Discipline](skills/principle-type-system-discipline/SKILL.md) stands alone.
- [file-pr](skills/file-pr/SKILL.md) and [leaving-pr-comments](skills/leaving-pr-comments/SKILL.md) come from the same tstack revision. File PR owns PR title, description, and filing rules, with the visual summary, door call, and before/after evidence from [mattpocock/skills `pr` at `bbadaa631c37`](https://github.com/mattpocock/skills/blob/bbadaa631c37af594e5a05c9cefacd9956136b18/skills/engineering/pr/SKILL.md), so they apply outside ayvbrg-mode; playbooks reach it only through Opening a PR, which owns deslop, commits, and stacks. Opening a PR, Babysit, Shipping, and modernize point at them, so PR titles, bodies, and comment attribution no longer depend on an always-applied rule.

Run `uv run --no-project config/agents/check-catalog.py` to check metadata, invocation parity, local links, provenance coverage, and the generated catalog. Run with `--write-index` after changing skill descriptions. Shared metadata follows [Codex skills](https://learn.chatgpt.com/docs/build-skills); sandbox and approval configuration remain separate under [agent approvals and security](https://learn.chatgpt.com/docs/agent-approvals-security).

The checker also verifies Markdown anchors, paired agent metadata, and known model/runner families.
