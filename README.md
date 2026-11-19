# Pstack for Codex and Claude Code

This catalog ports [upstream pstack](https://github.com/cursor/plugins/tree/bf0c7cd80abdbf7fe47b634978a7d1b4071f71a7/pstack) to Codex and Claude Code. Either main agent can call the other CLI through [Delegate](skills/delegate/SKILL.md). `ayvbrg-mode` is the local name for `poteto-mode`. Core skill behavior follows the pinned upstream source. CLI adaptations live directly in the affected skills; Delegate owns model selection and subagent transport.

## Start a task

Invoke `$ayvbrg-mode` in Codex or `/ayvbrg-mode` in Claude Code when you want its workflows. Use the same syntax for another skill's name.

```text
$ayvbrg-mode Add resumable uploads. Verify recovery after an app restart
and open a PR with the evidence. Leave it open for review.
```

Use `$how` for a traced explanation, `$why` for rationale from the commit and PR record, `$architect` for design, and `$interrogate` for an adversarial multi-model review in which only findings proven by a run survive. Every Autopilot PR owner runs [Sol loop](skills/sol-loop/SKILL.md) on its PR before it reports code-ready; say "sol loop" to run it on your own changes. The task playbooks open a PR after verification. `$teach-me` explains how the current change or subsystem works and why it was built that way. `$bro` restates the last response simply. Ask `$ayvbrg-help` which skill or playbook fits a task, or how to repair a run that went wrong.

The mode selects investigation, feature, bug-fix, refactoring, performance, prototype, multi-phase planning, verification, and delivery playbooks. Read the selected playbook for its complete steps. State any narrower stopping point in the request.

Use `dispatch plan <plan-id>` in the mode to run a plan through [Autopilot-stack](skills/ayvbrg-mode/playbooks/autopilot-stack.md), or [Autopilot-full](skills/ayvbrg-mode/playbooks/autopilot-full.md) when the request grants merges: each ticket or declared phase becomes one PR whose owner passes [Sol loop](skills/sol-loop/SKILL.md) before code-ready. Local planning skills own spec and ticket authoring.

Ask ayvbrg-mode to plan a multi-phase change to create one `.plans/<state>/<slug-id>/` folder with `plan.md`, `spec.md`, and tickets. The [Multi-phase plan playbook](skills/ayvbrg-mode/playbooks/multi-phase-plan.md) uses `ayvbrg-agent` for bounded read-only exploration and stops before coding. Later, `dispatch plan <plan-id>` runs the phases through Autopilot-stack.

Use [Automate me](skills/automate-me/SKILL.md) to create or revise a repeatable workflow as a workspace playbook. It loads Writing for agents and the target harness documentation before drafting and adds the workflow to the playbook index.

## Configure a workspace

Run `$setup-ayvbrg-skills` once per workspace. It inspects existing configuration, preserves saved preferences, and writes practical defaults for missing plan, domain-doc, and worktree settings under `docs/agents/`. Setup needs no interview. You can also request a change to just the worktree preferences.

[Worktree preferences](rules/worktrees.md) defines how workflows read `docs/agents/worktrees.md`. Delegates use the canonical workspace's configuration. Existing worktrees stay in place, and cleanup discovers them through Git even when they live outside the configured root.

## Configure models

Edit [the delegation table](skills/ayvbrg-mode/references/delegates.md) directly. It records your model choices with explicit model IDs, effort, thinking, fast settings, and the `pi`, `codex`, or `claude-code` runner. Pi rows use provider-qualified IDs such as `openai/gpt-6.2-sol`.

The table stores your model selections. [Delegate](skills/delegate/SKILL.md) translates those selections to the current runner's model and reasoning parameters and checks availability. Defaults do not establish account access. The Claude Code agent definitions and Codex Ayvbrg Agent supply instructions without model pins; the caller selects model and effort through Delegate. Every Codex agent file pins the default tier. Codex CI Watcher and Comment Sicko also pin GPT-6.2 Sol in their agent files; these standalone roles are separate from Delegate’s saved role selections. A session-only model override does not change saved settings.

## GPT-6 instruction migration

The October 2026 instruction update follows OpenAI's [GPT-6 migration guidance](https://developers.openai.com/api/docs/guides/latest-model) and [skills audit guidance](https://developers.openai.com/blog/rethinking-skills-and-prompts-for-gpt-6-astra). The saved OpenAI roles already use GPT-6 models. The update keeps their workload tiers and effort settings, along with the Claude roles used for independent perspectives.

[Never Block on the Human](skills/principle-never-block-on-the-human/SKILL.md) and [Prove It Works](skills/principle-prove-it-works/SKILL.md) follow the upstream text. The mode's Autonomy section and the Opening a PR playbook keep user-requested checkpoints, planning-only outputs, and publication boundaries explicit.

## Scope

Local plan skills own spec authoring, ticket breakdowns, and plan records. Ayvbrg mode can write a multi-phase plan and dispatch its PR phases. For full autopilot, [Autopilot-full](skills/ayvbrg-mode/playbooks/autopilot-full.md) assigns one owner per PR through merge, with independent verification and event-driven reconciliation. See [Claude Code, Codex, and T3 tools](skills/ayvbrg-mode/references/autopilot-runtime.md) for runtime commands. Cursor's hosted bot UI remains outside this workflow.

The local planning skills are installed alongside the pstack port. Nine skills come from [mattpocock/skills at `5863806dd4e1`](https://github.com/mattpocock/skills/tree/5863806dd4e15c63174bee4e7515a4256792ecfa/skills): `domain-modeling`, `grill-with-docs`, `prototype`, `research`, `to-spec`, and `to-tickets` from `engineering`, and `grilling`, `handoff`, and `writing-for-agents` from `productivity`. `tdd` is the pstack one. `grill-with-docs` differs from upstream by one setting: agents may invoke it. `to-spec` and `to-tickets` name `/setup-ayvbrg-skills` where upstream names its own setup skill. The remaining local utilities are listed separately in [the reference](REFERENCE.md).

## Install and verify

Run `./link-agent-skills.sh` from the checkout intended to provide your active configuration, then `./link-agent-skills.sh check`. See [installation details](REFERENCE.md#installation-and-updates). Publishing a PR does not activate that checkout.

The installer configures Codex and Claude Code. Both load the shared skills, rules, and global instructions. [Delegate](skills/delegate/SKILL.md#choose-the-runner) applies the current host’s transport rules first, then uses native agents, T3 tasks, Herdr or Rex panes, or attached CLI tasks as supported. Delegates default to `ayvbrg-agent` unless the orchestrator selects another definition. Claude Code CLI loads it with `--agent`; Codex CLI receives its instructions in the brief.

Behavioral rules remain Markdown instructions linked from `AGENTS.md` and the relevant skills. [Native Codex rules](https://learn.chatgpt.com/docs/agent-configuration/rules) govern command execution permissions; they do not replace these workflow instructions.

## Selective upstream updates

The original baseline remains `53e579f1481697931fc44f5445171397cfa2b24b`. Selected workflow changes were imported from [pstack at 4e5b1cf2ccb0](https://github.com/cursor/plugins/tree/4e5b1cf2ccb0ea3716f08c8ee0a5856b5ab93536/pstack): stack and Orchestrate, Swarm evidence, Babysit ownership, Shipping lane reuse, append-only decision trails, Architect red flags, measurement checks, and Reflect findings without quotas. The [upstream comparison](https://github.com/cursor/plugins/compare/53e579f1481697931fc44f5445171397cfa2b24b...4e5b1cf2ccb0ea3716f08c8ee0a5856b5ab93536) records the source changes. This is a selective import, not a claim that the entire catalog matches that revision.

The Autopilot playbooks follow upstream: [stack](skills/ayvbrg-mode/playbooks/autopilot-stack.md) delivers a verified chain for the user to land and [full](skills/ayvbrg-mode/playbooks/autopilot-full.md) permits owner merges under the user's grant. Each owner runs Sol loop on its PR before it reports code-ready. [Orchestrate](skills/ayvbrg-mode/playbooks/orchestrate.md) runs a standing program. Autopilot-full's queue intake keeps the `.plans` records, and Delegate keeps the Codex/Claude/T3 transport choices.

[Benchmark checklist](skills/benchmark-checklist/SKILL.md) and [Explain the Number](skills/principle-explain-the-number/SKILL.md) vet measured performance and eval claims. Cursor-hosted bot routines remain excluded.

## October 2026 reconciliation

The catalog was compared against [pstack at `c742dd61706f`](https://github.com/cursor/plugins/tree/c742dd61706fbacc1b95f1a20b7b988cf096ce6c/pstack). [The machine-readable provenance](pstack-provenance.json) maps every local skill, excluded hosted feature, and retained adaptation. The local port carries the upstream Arena, goal-restatement, and measurement improvements while retaining its Codex/Claude transport and local plan-record adaptations. Cursor-only bot UI features remain excluded.

Unattended work uses the task’s existing scope and reasonable reversible defaults. Local setup interviews, repeated approval checks, and redundant access gates are removed. Explicit user stops and host-enforced permissions still apply. See [Never Block on the Human](skills/principle-never-block-on-the-human/SKILL.md).

## November 2026 reconciliation

The catalog was compared skill by skill against [pstack at `bf0c7cd80abd`](https://github.com/cursor/plugins/tree/bf0c7cd80abdbf7fe47b634978a7d1b4071f71a7/pstack). Every core skill (an entry with an `upstreamPath` in [the provenance file](pstack-provenance.json)) now carries the upstream text with the local renames and the adaptations that file lists. Ported from upstream: the one-file `how` and `why`, the retired `how` and `why` model roles, the new arena vendor rule for the cross-judge, Sharpen's prototype sentence, Reflect's model and example text, the Statechart script fixes, and the trimmed principle and workflow prose from upstream's cuts. Interrogate is the upstream adversarial review again; the local review modes and the code-review trigger are gone.

Kept local, and why:

- `ayvbrg-mode` follows upstream wording, with Delegate in place of Cursor's `Task` tool and the local browser and terminal control tools. Its Autopilot-full, Autopilot-stack, and Orchestrate playbooks are upstream's, with `gh` only and each PR owner passing Sol loop before code-ready. Autopilot-full's queue intake paragraph replaces the local Autopilot and Implement spec playbooks and the plan-execution references. Babysit, Shipping, Opening a PR, Multi-phase plan, and Prototype keep their local T3, `gh`, and `.plans` adaptations.
- `setup-ayvbrg-skills` configures the workspace (`.plans`, domain documents, worktrees) and edits [the delegation table](skills/ayvbrg-mode/references/delegates.md) for models, because this catalog has no Cursor rules file.
- `automate-me` writes a workspace playbook under `docs/agents/playbooks/`, with upstream's transcript mining as an optional step, because personal mode skills are not used here.
- `show-me-your-work` keeps the tracker decision-log location when a workspace has `docs/agents/issue-tracker.md`.
- `bro` keeps the CONTEXT.md ubiquitous-language clause, which pairs with the local domain-modeling skill.
- `scripts/check-plan.mjs` returns as a linter for plans written in upstream's checklist shape; `watch-pr` and `worktree-audit.sh` keep their local fixes.
- `typescript-best-practices` is removed from the catalog; [Type System Discipline](skills/principle-type-system-discipline/SKILL.md) stands alone.
- Review loop is replaced by [Sol loop](skills/sol-loop/SKILL.md) from [tstack](https://github.com/t3dotgg/tstack/blob/11e37a74d0a6868c121cd0910ab2b3bd9873b92a/skills/sol-loop/SKILL.md), unchanged.
- [file-pr](skills/file-pr/SKILL.md) and [leaving-pr-comments](skills/leaving-pr-comments/SKILL.md) come from the same tstack revision. Opening a PR, Babysit, Shipping, commit-push, and modernise point at them, so PR titles, bodies, and comment attribution no longer depend on an always-applied rule.

Run `uv run --no-project config/agents/check-catalog.py` to check metadata, invocation parity, local links, provenance coverage, and the generated catalog. Run with `--write-index` after changing skill descriptions. Shared metadata follows [Codex skills](https://learn.chatgpt.com/docs/build-skills); sandbox and approval configuration remain separate under [agent approvals and security](https://learn.chatgpt.com/docs/agent-approvals-security).

The checker also verifies Markdown anchors, paired agent metadata, and known model/runner families. Its regression fixtures run with `uv run --no-project --with pyyaml python -m unittest discover -s config/agents/tests`.
