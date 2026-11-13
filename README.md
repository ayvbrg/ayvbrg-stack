# Pstack for Codex and Claude Code

This catalog ports [upstream pstack](https://github.com/cursor/plugins/tree/c742dd61706fbacc1b95f1a20b7b988cf096ce6c/pstack) to Codex and Claude Code. Either main agent can call the other CLI through [Delegate](skills/delegate/SKILL.md). `ayvbrg-mode` is the local name for `poteto-mode`. Core skill behavior follows the pinned upstream source. CLI adaptations live directly in the affected skills; Delegate owns model selection and subagent transport.

## Start a task

Invoke `$ayvbrg-mode` in Codex or `/ayvbrg-mode` in Claude Code when you want its workflows. Use the same syntax for another skill's name.

```text
$ayvbrg-mode Add resumable uploads. Verify recovery after an app restart
and open a PR with the evidence. Leave it open for review.
```

Use `$how` for a traced explanation, `$why` for rationale, `$architect` for design, and `$interrogate` for a review in the parent, or request adversarial mode for two independent reviewers. Feature, bug-fix, refactoring, performance, and hillclimb playbooks run the [Review loop playbook](skills/ayvbrg-mode/playbooks/review-loop.md) before opening a PR: one `review-loop reviewer` from the model table and minimal fixes within three rounds. Autopilot and Implement spec run it at `panel` depth with both adversarial Interrogate reviewers, after all scoped tickets and changes are integrated and verified. Ordinary reviews use Interrogate directly. `$teach` explains the current subject in plain language; `$bro` restates the last response simply. Interrogate uses the local review modes described above. Ask `$ayvbrg-help` which skill or playbook fits a task, or how to repair a run that went wrong.

The mode selects investigation, feature, bug-fix, refactoring, performance, prototype, multi-phase planning, verification, and delivery playbooks. Read the selected playbook for its complete steps. State any narrower stopping point in the request.

Use `implement-spec` with an existing spec and its tickets to run the [Implement spec playbook](skills/ayvbrg-mode/playbooks/implement-spec.md). It runs concurrent implementers and merger workers, runs the review loop at `panel` depth, cleans up worker worktrees, then opens one ready PR and stops. Local planning skills own spec and ticket authoring.

[Plan startup](skills/ayvbrg-mode/references/plan-startup.md) reuses records when the request selects a plan or needs a durable program. Ordinary tasks go directly to their task playbook. The current chat remains the main thread and workers are its delegates.

Ask ayvbrg-mode to plan a multi-phase change to create one `.plans/<state>/<slug-id>/` folder with `plan.md`, `spec.md`, and tickets. The [Multi-phase plan playbook](skills/ayvbrg-mode/playbooks/multi-phase-plan.md) uses `ayvbrg-agent` for bounded read-only exploration and stops before coding. Later, `dispatch plan <plan-id>` in the mode runs the ready PR phases through [Autopilot](skills/ayvbrg-mode/playbooks/autopilot.md).

Use [Automate me](skills/automate-me/SKILL.md) to create or revise a repeatable workflow as a workspace playbook. It loads Writing for agents and the target harness documentation before drafting and adds the workflow to the playbook index.

## Configure a workspace

Run `$setup-ayvbrg-skills` once per workspace. It inspects existing configuration, preserves saved preferences, and writes practical defaults for missing plan, domain-doc, and worktree settings under `docs/agents/`. Setup needs no interview. You can also request a change to just the worktree preferences.

[Worktree preferences](rules/worktrees.md) defines how workflows read `docs/agents/worktrees.md`. Delegates use the canonical workspace's configuration. Existing worktrees stay in place, and cleanup discovers them through Git even when they live outside the configured root.

## Configure models

Edit [the delegation table](skills/ayvbrg-mode/references/delegates.md) directly. It records your model choices with explicit model IDs, effort, thinking, fast settings, and the `pi`, `codex`, or `claude-code` runner. Pi rows use provider-qualified IDs such as `openai/gpt-6.1-sol`.

The table stores your model selections. [Delegate](skills/delegate/SKILL.md) translates those selections to the current runner's model and reasoning parameters and checks availability. Defaults do not establish account access. The Claude Code agent definitions and Codex Ayvbrg Agent supply instructions without model pins; the caller selects model and effort through Delegate. Codex CI Watcher and Comment Sicko pin their Luna settings in their agent files; these standalone roles are separate from Delegate’s saved role selections. A session-only model override does not change saved settings.

## GPT-6 instruction migration

The October 2026 instruction update follows OpenAI's [GPT-6 migration guidance](https://developers.openai.com/api/docs/guides/latest-model) and [skills audit guidance](https://developers.openai.com/blog/rethinking-skills-and-prompts-for-gpt-6-astra). The saved OpenAI roles already use GPT-6 models. The update keeps their workload tiers and effort settings, along with the Claude roles used for independent perspectives.

[Never Block on the Human](skills/principle-never-block-on-the-human/SKILL.md) owns completion and authorization. [Prove It Works](skills/principle-prove-it-works/SKILL.md) owns verification scope and stopping criteria. Workflow callers use these rules so a routine edit can finish with focused evidence, while architectural choices still receive design exploration. User-requested checkpoints, planning-only outputs, and publication boundaries remain explicit.

## Scope

Local plan skills own spec authoring, ticket breakdowns, and plan records. Ayvbrg mode can write a multi-phase plan and dispatch its PR phases. For full autopilot, [Autopilot-full](skills/ayvbrg-mode/playbooks/autopilot-full.md) assigns one owner per PR through merge, with independent verification and event-driven reconciliation. See [Claude Code, Codex, and T3 tools](skills/ayvbrg-mode/references/autopilot-runtime.md) for runtime commands. Cursor's hosted bot UI remains outside this workflow.

The local planning skills and selected Matt engineering skills are installed alongside the pstack port. The remaining local utilities are listed separately in [the reference](REFERENCE.md).

## Install and verify

Run `./link-agent-skills.sh` from the checkout intended to provide your active configuration, then `./link-agent-skills.sh check`. See [installation details](REFERENCE.md#installation-and-updates). Publishing a PR does not activate that checkout.

The installer configures Codex and Claude Code. Both load the shared skills, rules, and global instructions. [Delegate](skills/delegate/SKILL.md#choose-the-runner) applies the current host’s transport rules first, then uses native agents, T3 tasks, Herdr or Rex panes, or attached CLI tasks as supported. Delegates default to `ayvbrg-agent` unless the orchestrator selects another definition. Claude Code CLI loads it with `--agent`; Codex CLI receives its instructions in the brief.

Behavioral rules remain Markdown instructions linked from `AGENTS.md` and the relevant skills. [Native Codex rules](https://learn.chatgpt.com/docs/agent-configuration/rules) govern command execution permissions; they do not replace these workflow instructions.

## Selective upstream updates

The original baseline remains `53e579f1481697931fc44f5445171397cfa2b24b`. Selected workflow changes were imported from [pstack at 4e5b1cf2ccb0](https://github.com/cursor/plugins/tree/4e5b1cf2ccb0ea3716f08c8ee0a5856b5ab93536/pstack): stack and Orchestrate, Swarm evidence, Babysit ownership, Shipping lane reuse, append-only decision trails, Architect red flags, measurement checks, and Reflect findings without quotas. The [upstream comparison](https://github.com/cursor/plugins/compare/53e579f1481697931fc44f5445171397cfa2b24b...4e5b1cf2ccb0ea3716f08c8ee0a5856b5ab93536) records the source changes. This is a selective import, not a claim that the entire catalog matches that revision.

The [Autopilot playbook](skills/ayvbrg-mode/playbooks/autopilot.md) replaces the plan-dispatch skill and retains `.plans` execution. Ayvbrg-mode routes each workflow directly to its playbook; they share [plan execution](skills/ayvbrg-mode/references/execute-plan.md). Plain mode delivers verified ready PRs; [stack](skills/ayvbrg-mode/playbooks/autopilot-stack.md) delivers a verified chain for the user to land; [full](skills/ayvbrg-mode/playbooks/autopilot-full.md) permits owner merges under the user's grant. [Orchestrate](skills/ayvbrg-mode/playbooks/orchestrate.md) scales verification to each program unit. Orchestrate also invalidates dependent receipts when a prerequisite changes. All preserve local records, saved models, and Delegate's Codex/Claude/T3 transport choices. A PR opens after its review loop passes or records a skip; Swarm remains separate.

[Benchmark checklist](skills/benchmark-checklist/SKILL.md) and [Explain the Number](skills/principle-explain-the-number/SKILL.md) vet measured performance and eval claims. Cursor-hosted bot routines remain excluded.

## October 2026 reconciliation

The catalog was compared against [pstack at `c742dd61706f`](https://github.com/cursor/plugins/tree/c742dd61706fbacc1b95f1a20b7b988cf096ce6c/pstack). [The machine-readable provenance](pstack-provenance.json) maps every local skill, excluded hosted feature, and retained adaptation. The local port carries the upstream Arena, goal-restatement, and measurement improvements while retaining its Codex/Claude transport and local plan-record adaptations. Cursor-only bot UI features remain excluded.

Unattended work uses the task’s existing scope and reasonable reversible defaults. Local setup interviews, repeated approval checks, and redundant access gates are removed. Explicit user stops and host-enforced permissions still apply. See [Never Block on the Human](skills/principle-never-block-on-the-human/SKILL.md).

Run `uv run --no-project config/agents/check-catalog.py` to check metadata, invocation parity, local links, provenance coverage, and the generated catalog. Run with `--write-index` after changing skill descriptions. Shared metadata follows [Codex skills](https://learn.chatgpt.com/docs/build-skills); sandbox and approval configuration remain separate under [agent approvals and security](https://learn.chatgpt.com/docs/agent-approvals-security).

The checker also verifies Markdown anchors, paired agent metadata, and known model/runner families. Its regression fixtures run with `uv run --no-project --with pyyaml python -m unittest discover -s config/agents/tests`.
